def remove_duplicates(items):
    """Keep only the first occurrence of every element."""
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def list_counts(items):
    """Count the occurrences of each element in a list."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def reverse_dict(dictionary):
    """Exchange keys and values; later keys win if a value repeats."""
    result = {}
    for key, value in dictionary.items():
        result[value] = key
    return result
