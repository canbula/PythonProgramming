def remove_duplicates(lst):
    result = []

    for item in lst:
        if item not in result:
            result.append(item)

    return result


def list_counts(lst):
    counts = {}

    for item in lst:
        counts[item] = counts.get(item, 0) + 1

    return counts


def reverse_dict(dictionary):
    result = {}

    for key, value in dictionary.items():
        result[value] = key

    return result
