#!/usr/bin/env python3
"""
TP-Link Router (TL-WR820N UI) Read-Only Audit Script
====================================================
Connects to http://192.168.1.1, navigates the icon-based UI, captures screenshots,
and prints an audit report. Strictly read-only (blocks Save/Apply/Reboot).

SETUP:
    pip install playwright
    playwright install chromium

RUN:
    python tplink_audit.py
"""

import os
import re
import sys
from playwright.sync_api import sync_playwright

# ---------------------------------------------------------------- CONFIG
ROUTER_URL = "http://192.168.1.1"
USERNAME   = "admin"
PASSWORD   = "Warghade@123"
OUTDIR     = os.getcwd()
VIEWPORT   = {"width": 1440, "height": 900}
HEADLESS   = False

# --------------------------------------------------------------- PATTERNS
MAC_RE = re.compile(r"(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}")
IP_RE  = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

# Never click these
FORBIDDEN_ACTION = re.compile(
    r"^(?:save(?:\s*(?:&|and)?\s*apply)?|apply|ok|submit|confirm|reboot|"
    r"restart|reset|factory\s*reset|upgrade|firmware\s*update|delete|remove|"
    r"disconnect|log\s*out|logout)$",
    re.I,
)

# --------------------------------------------------------------- HELPERS
def safe_filename(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_.-]+", "_", s).strip("_")
    return (s or "page")[:80]

def is_forbidden(text: str) -> bool:
    return bool(text and FORBIDDEN_ACTION.match(text.strip()))

def all_page_text(page) -> str:
    chunks = []
    for f in page.frames:
        try:
            t = f.inner_text("body", timeout=1500)
            if t:
                chunks.append(t)
        except Exception:
            pass
    return "\n".join(chunks)

def shot(page, path: str) -> None:
    try:
        page.screenshot(path=path, full_page=False)
        print(f"[shot] {path}")
    except Exception as e:
        print(f"[shot FAIL] {path}: {e}")

def login(page) -> bool:
    page.wait_for_timeout(2500)
    pwd_el = user_el = None
    
    # Find password field
    for f in page.frames:
        try:
            pwd_el = f.query_selector("input[type=password]")
        except Exception:
            pwd_el = None
        if pwd_el:
            try:
                user_el = f.query_selector("input[type=text]")
            except Exception:
                pass
            break

    if not pwd_el:
        print("[login] No password field found — assuming already authenticated.")
        return True

    if user_el:
        try:
            user_el.fill(USERNAME, timeout=2000)
        except Exception:
            pass

    try:
        pwd_el.fill(PASSWORD, timeout=3000)
    except Exception as e:
        print(f"[login] Could not fill password: {e}")
        return False

    # Submit
    submitted = False
    for f in page.frames:
        for sel in ("button[type=submit]", "input[type=submit]", "a:has-text('Login')", "button:has-text('Login')"):
            try:
                btn = f.query_selector(sel)
                if btn:
                    btn.click(timeout=3000)
                    submitted = True
                    break
            except Exception:
                continue
        if submitted:
            break

    if not submitted:
        try:
            pwd_el.press("Enter")
        except Exception:
            pass

    page.wait_for_timeout(4000)
    try:
        page.wait_for_load_state("networkidle", timeout=10000)
    except Exception:
        pass
    return True

def click_ui_element(page, target_text: str) -> bool:
    """Finds text anywhere on the page and clicks its nearest clickable container."""
    # 1. Try standard text locators first
    try:
        loc = page.get_by_text(target_text, exact=True).first
        if loc.is_visible():
            loc.click(timeout=3000)
            return True
    except Exception:
        pass

    # 2. Fallback: Search for any element containing the text, go up 1-2 levels, and click
    tlow = target_text.lower()
    for f in page.frames:
        for tag in ["a", "button", "div", "li", "span"]:
            try:
                elements = f.query_selector_all(tag)
                for el in elements:
                    try:
                        txt = (el.inner_text(timeout=200) or "").strip()
                        if txt.lower() == tlow and not is_forbidden(txt):
                            # Try to click the parent element (often the actual icon wrapper)
                            parent = el.evaluate_handle("node => node.parentElement")
                            parent_el = parent.as_element()
                            if parent_el:
                                parent_el.click(timeout=2000)
                                return True
                            el.click(timeout=2000)
                            return True
                    except Exception:
                        continue
            except Exception:
                pass
    return False

# --------------------------------------------------------------- MAIN
def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=HEADLESS)
        ctx = browser.new_context(viewport=VIEWPORT, ignore_https_errors=True)
        page = ctx.new_page()

        page.on("dialog", lambda d: (print(f"[dialog] {d.message!r} -> accept"), d.accept()))
        page.set_default_timeout(8000)
        page.set_default_navigation_timeout(25000)

        try:
            page.goto(ROUTER_URL, wait_until="domcontentloaded")
        except Exception as e:
            print(f"[!] Cannot reach {ROUTER_URL}: {e}")
            browser.close()
            sys.exit(1)

        if not login(page):
            print("[!] Login may have failed — continuing in case it's a false alarm.")

        state = {
            "visited": [],
            "texts": {},
            "devices": set(),
            "shot_idx": 0,
            "wifi_info": [],
            "congestion": []
        }

        def visit(name: str):
            state["shot_idx"] += 1
            fname = f"{state['shot_idx']:02d}_{safe_filename(name)}.png"
            shot(page, os.path.join(OUTDIR, fname))
            state["visited"].append((name, fname))
            txt = all_page_text(page)
            state["texts"][name] = txt

            # Extract Devices (IP + MAC)
            for line in txt.splitlines():
                macs = MAC_RE.findall(line)
                ips = IP_RE.findall(line)
                if macs:
                    ip = ips[0] if ips else "Unknown IP"
                    for mac in macs:
                        state["devices"].add((ip, mac.upper()))
            
            # Extract Wi-Fi & Congestion info
            if "wireless" in name.lower() or "survey" in name.lower() or "advanced" in name.lower():
                for line in txt.splitlines():
                    l = line.strip()
                    if not l: continue
                    if re.search(r"\b(channel|bandwidth|width|2\.4|5g|security|wpa|wep)\b", l, re.I):
                        state["wifi_info"].append(f"[{name}] {l}")
                    if re.search(r"\b(channel|ch)\b.*\d", l, re.I) and len(l) < 200:
                        state["congestion"].append(f"[{name}] {l}")

            print(f"[nav ] Visited {name} -> {fname}")

        # --- NAVIGATION FLOW ---

        # 1. Network Map (Home)
        visit("Network Map")
        
        # 2. Click the "Clients" Icon on the Network Map
        if click_ui_element(page, "Clients"):
            page.wait_for_timeout(2500)
            visit("Clients_List")
        else:
            print("[skip] Could not find 'Clients' icon on the Network Map.")

        # 3. Top Bar: Wireless
        if click_ui_element(page, "Wireless"):
            page.wait_for_timeout(2500)
            visit("Wireless_Settings")

            # Sub-menu inside Wireless (e.g., Wireless Settings, Guest Network)
            if click_ui_element(page, "Wireless Settings"):
                page.wait_for_timeout(2000)
                visit("Wireless_Settings_Detail")
            if click_ui_element(page, "Guest Network"):
                page.wait_for_timeout(2000)
                visit("Guest_Network")

        # 4. Top Bar: Advanced
        if click_ui_element(page, "Advanced"):
            page.wait_for_timeout(3000)
            visit("Advanced_Menu")

            # Drill into Advanced sub-menus
            for sub in ["Wireless", "DHCP", "DHCP Client List", "System Tools", "Diagnostics", "Network"]:
                if click_ui_element(page, sub):
                    page.wait_for_timeout(2500)
                    visit(f"Advanced_{sub}")

        # 5. Top Bar: Internet
        if click_ui_element(page, "Internet"):
            page.wait_for_timeout(2500)
            visit("Internet_Status")

        # ---------- REPORT ----------
        print("\n" + "=" * 72)
        print(" TP-LINK (TL-WR820N) READ-ONLY AUDIT REPORT")
        print("=" * 72)

        print("\n[Pages visited / screenshots saved]")
        for name, fn in state["visited"]:
            print(f"  - {name:<28s}  ->  {fn}")

        print("\n[1] Wi-Fi bands / channels / widths")
        if state["wifi_info"]:
            for info in state["wifi_info"][:30]:  # limit output length
                print(f"  {info}")
        else:
            print("  (Check the saved Wireless screenshots for channel/width settings)")

        print("\n[2] Neighbour networks / channel congestion")
        if state["congestion"]:
            for c in state["congestion"][:20]:
                print(f"  {c}")
        else:
            print("  (No explicit survey/scan data found in text. You may need to manually click 'Scan' in the router UI.)")

        print("\n[3] Connected devices (IP / MAC)")
        if state["devices"]:
            for ip, mac in sorted(state["devices"], key=lambda x: (x[0], x[1])):
                print(f"  IP: {ip:<18s}  MAC: {mac}")
        else:
            print("  (No MAC/IP table found. Check 02_Clients_List.png and Advanced_DHCP screenshots.)")

        print("\n[4] Potential network slow-downs / misconfigurations")
        all_text = "\n".join(state["texts"].values())
        findings = []
        if re.search(r"\b(wep|tkip)\b", all_text, re.I):
            findings.append("Weak encryption in use (WEP/TKIP). Upgrade to WPA2-PSK AES.")
        if re.search(r"\bopen\s*(?:network|security)\b", all_text, re.I):
            findings.append("At least one SSID appears to be OPEN / unsecured.")
        if re.search(r"\b20\s*mhz\b", all_text, re.I):
            findings.append("20 MHz channel width detected. Change to 20/40 MHz or 40 MHz if interference allows.")
        if re.search(r"\b(qos|bandwidth\s*control)\b", all_text, re.I):
            findings.append("QoS / Bandwidth Control is present — check for per-client limits.")
        
        if findings:
            for i, f in enumerate(findings, 1):
                print(f"  {i}. {f}")
        else:
            print("  (No obvious red flags from text alone — inspect screenshots).")

        print(f"\nDone. Screenshots saved in: {OUTDIR}")
        browser.close()

if __name__ == "__main__":
    main()
