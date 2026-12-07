def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    results = []
    for i in range(len(movies)):
        row = []
        for j in range(len(tastes[0])):
            total = 0
            for k in range(len(tastes)):
                    total += movies[i][k] * tastes[k][j]
            row.append(total)
        results.append(row)

    return results