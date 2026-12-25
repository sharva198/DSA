from bst_tokens import TokenBST


def test_token_bst_workflow() -> None:
    bst = TokenBST()
    tokens = [50, 30, 70, 20, 40, 60, 80, 10]
    for t in tokens:
        bst.insert(t)

    assert bst.inorder() == [10, 20, 30, 40, 50, 60, 70, 80]
    assert bst.search(40) is True
    assert bst.search(99) is False
    assert bst.min_token() == 10
    assert bst.max_token() == 80

    bst.delete(70)
    assert bst.inorder() == [10, 20, 30, 40, 50, 60, 80]
    assert bst.search(70) is False


if __name__ == "__main__":
    test_token_bst_workflow()
    print("BST token tests passed.")
