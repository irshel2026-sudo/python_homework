def merge_sorted_lists(list1: list, list2: list, reverse: bool = False) -> list:
    """აერთიანებს ორ ზრდადობით დალაგებულ სიას ერთ დალაგებულ სიაში (sort/sorted-ის გარეშე)."""
    merged = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    while i < len(list1):
        merged.append(list1[i])
        i += 1

    while j < len(list2):
        merged.append(list2[j])
        j += 1

    if reverse:
        return merged[::-1]
    return merged


if __name__ == "__main__":
    print(merge_sorted_lists([1, 3, 10], [0, 4, 7, 9]))
    print(merge_sorted_lists([1, 3, 10], [0, 4, 7, 9], True))
    print(merge_sorted_lists([2, 5, 5], [1, 5, 8], reverse=False))
    print(merge_sorted_lists([], [1, 2, 3], reverse=True))
