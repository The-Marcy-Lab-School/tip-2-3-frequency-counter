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


# A: Fill in the table without running anything, then check in the REPL.
#    expression                                  value       type
#    "taco" in {}
#    {}.get("taco", 0)
#    {"taco": 2}.get("taco", 0)
#    {"taco": 2}.get("taco", 0) + 1

# B: 1. Why did tally_crash stop on the very first order?
#    2. Why is every count 1 in tally_reset?
#    3. tally_if and tally_get give back the same counts.
#       What does .get(item, 0) do that the if statement does in tally_if?


# C: Run this file. The function now prints the counts after every order.
def tally_get_loud(orders):
    counts = {}
    for item in orders:
        counts[item] = counts.get(item, 0) + 1
        print("after", item, counts)
    return counts


print(tally_get_loud(orders))

# When did "taco" get its first count, and what was it before that?

# Then run this in the REPL. The keys are in a different order.
# >>> {'a': 1, 'b': 2} == {'b': 2, 'a': 1}


# Rule:
