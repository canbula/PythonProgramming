def remove_duplicates(seq: list) -> list:
    # Keep an item only at the index where it appears for the first time.
    return [item for i, item in enumerate(seq) if seq.index(item) == i]


def list_counts(seq: list) -> dict:
    counts = {}
    for item in seq:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts


def reverse_dict(d: dict) -> dict:
    # If a value is repeated, the last key with that value is kept.
    return dict(zip(d.values(), d.keys()))
