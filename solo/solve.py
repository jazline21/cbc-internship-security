
def count_at_least(rows, t):
    if type(t) != int or t < 0:
        raise ValueError("Invalid t")

    counts = {}

    for row in rows:
        if row["num"] >= t:
            country = row["cat"]
            counts[country] = counts.get(country, 0) + 1

    result = [[country, count] for country, count in counts.items()]
    result.sort(key=lambda x: (-x[1], x[0]))

    return result
