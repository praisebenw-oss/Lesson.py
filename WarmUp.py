scores = [20, 40, 44, 70, 65, 52, 31, 55, 61, 39]

def total_score(scores):
    total = 0
    for score in scores:
        total += score
    return total

def max_score(scores):
    maximum = scores[0]
    for score in scores:
        if score > maximum:
            maximum = score
    return maximum

def min_score(scores):
    minimum = scores[0]
    for score in scores:
        if score < minimum:
            minimum = score
    return minimum

def average_score(scores):
    tot = total_score(scores)
    average = tot / len(scores)
    return average

def results():
    print(total_score(scores))
    print(max_score(scores))
    print(min_score(scores))
    print(average_score(scores))

result = results()
print(result)