# A food truck wants to know how many times each item was ordered today.
# Four engineers each wrote a function to count them.
# Predict each print before you run the file. What mistake do the first three make?


orders = ["taco", "bowl", "taco", "wrap", "taco"]
def tally_crash(orders):
    counts = {}
    for item in orders:
        counts[item] = counts[item] + 1
    return counts

print(tally_crash(orders))
# Prediction:
# Actual:
# Mistake: 

orders = ["taco", "bowl", "taco", "wrap", "taco"]
def tally_reset(orders):
    counts = {}
    for item in orders:
        counts[item] = 1
    return counts

print(tally_reset(orders))
# Prediction:
# Actual:
# Mistake: 


orders = ["taco", "bowl", "taco", "wrap", "taco"]
def tally_if(orders):
    counts = {}
    for item in orders:
        if item not in counts:
            counts[item] = 0
        counts[item] = counts[item] + 1
    return counts

print(tally_if(orders))
# Prediction:
# Actual:
# Mistake: 


orders = ["taco", "bowl", "taco", "wrap", "taco"]
def tally_get(orders):
    counts = {}
    for item in orders:
        counts[item] = counts.get(item, 0) + 1
    return counts

print(tally_get(orders))
# Prediction:
# Actual:
# Why it works: 


