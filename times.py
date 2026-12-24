def countFrequency(arr: List[int]) -> List[int]:
    freq = [0] * 101
    for num in arr:
        freq[num - 900] += 1
    return freq