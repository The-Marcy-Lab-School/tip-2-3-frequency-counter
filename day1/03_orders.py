orders = ["taco", "bowl", "taco", "wrap", "taco"]


def tally_crash(orders):
    counts = {}
    for item in orders:
        counts[item] = counts[item] + 1
    return counts


def tally_reset(orders):
    counts = {}
    for item in orders:
        counts[item] = 1
    return counts


def tally_if(orders):
    counts = {}
    for item in orders:
        if item not in counts:
            counts[item] = 0
        counts[item] = counts[item] + 1
    return counts


def tally_get(orders):
    counts = {}
    for item in orders:
        counts[item] = counts.get(item, 0) + 1
    return counts


# Modify 1: count the orders even when people typed them with capitals → tally_lower(["Taco", "bowl", "taco"]) gives {'taco': 2, 'bowl': 1}
def tally_lower(orders):
    pass


print(tally_lower(["Taco", "bowl", "taco"]))  # → {'taco': 2, 'bowl': 1}


# Modify 2 (extra): give back the item ordered the most → most_ordered(orders) gives 'taco'
def most_ordered(orders):
    pass


print(most_ordered(orders))  # → taco


# Modify 3 (extra): give back a list of the items ordered exactly once → ordered_once(orders) gives ['bowl', 'wrap']
def ordered_once(orders):
    pass


print(ordered_once(orders))  # → ['bowl', 'wrap']
