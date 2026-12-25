from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TokenNode:
    token: int
    left: TokenNode | None = None
    right: TokenNode | None = None


class TokenBST:
    """Binary Search Tree for unique exam/lab token numbers."""

    def __init__(self) -> None:
        self.root: TokenNode | None = None

    def insert(self, token: int) -> None:
        self.root = self._insert(self.root, token)

    def _insert(self, node: TokenNode | None, token: int) -> TokenNode:
        if node is None:
            return TokenNode(token)
        if token < node.token:
            node.left = self._insert(node.left, token)
        elif token > node.token:
            node.right = self._insert(node.right, token)
        return node

    def search(self, token: int) -> bool:
        curr = self.root
        while curr is not None:
            if token == curr.token:
                return True
            curr = curr.left if token < curr.token else curr.right
        return False

    def inorder(self) -> list[int]:
        result: list[int] = []

        def dfs(node: TokenNode | None) -> None:
            if node is None:
                return
            dfs(node.left)
            result.append(node.token)
            dfs(node.right)

        dfs(self.root)
        return result

    def min_token(self) -> int | None:
        if self.root is None:
            return None
        curr = self.root
        while curr.left is not None:
            curr = curr.left
        return curr.token

    def max_token(self) -> int | None:
        if self.root is None:
            return None
        curr = self.root
        while curr.right is not None:
            curr = curr.right
        return curr.token

    def delete(self, token: int) -> None:
        self.root = self._delete(self.root, token)

    def _delete(self, node: TokenNode | None, token: int) -> TokenNode | None:
        if node is None:
            return None
        if token < node.token:
            node.left = self._delete(node.left, token)
        elif token > node.token:
            node.right = self._delete(node.right, token)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.token = successor.token
            node.right = self._delete(node.right, successor.token)
        return node


if __name__ == "__main__":
    bst = TokenBST()
    for t in [50, 30, 70, 20, 40, 60, 80, 10]:
        bst.insert(t)

    print("Inorder:", bst.inorder())
    print("Has 40:", bst.search(40))
    print("Min / Max:", bst.min_token(), bst.max_token())
    bst.delete(70)
    print("After deleting 70:", bst.inorder())
