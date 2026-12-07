import numpy as np
def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    i=0
    j=0
    scores =[] 
    for row in movies:
        scores.append(np.dot(row,taste))

    return scores