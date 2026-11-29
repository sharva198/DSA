def uniqueOccurrences(arr: List[int]) -> bool:
    counts = Counter(arr)
    frequencies = counts.values()
    return len(frequencies) == len(set(frequencies))