def find_duplicate_items(restocks):
    """
    Takes a list of (item_name, quantity) tuples.
    Returns a dict of {item_name: combined_quantity} for items
    that appear more than once. Items appearing only once are excluded.
    """
    counts = {}
    totals = {}

    for name, quantity in restocks:
        counts[name] = counts.get(name, 0) + 1
        totals[name] = totals.get(name, 0) + quantity

    duplicates = {name: total for name, total in totals.items() if counts[name] > 1}
    return duplicates

restocks = [("apple", 5), ("banana", 3), ("apple", 2), ("cherry", 1), ("berries", 7), ("apple", 3), ("berries", 4)]
print(find_duplicate_items(restocks))