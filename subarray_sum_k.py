def subarray_sum(nums: list[int], k: int) -> int:
    seen: dict[int, int] = {0: 1}
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num
        count += seen.get(prefix_sum - k, 0)
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3
    assert subarray_sum([], 0) == 0
    assert subarray_sum([5], 5) == 1
    assert subarray_sum([-2, -1, 2, 1], 1) == 2
    print("All test cases passed.")
