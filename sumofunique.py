from collections import Counter

def sumOfUnique(nums: List[int]) -> int:
    counts = Counter(nums)
    return sum(num for num, count in counts.items() if count == 1)