def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    # dist = ((b[0]-a[0])**2 + (b[1]-a[1])**2)**0.5
    
    dist = sum((x-y)**2 for x,y in zip(a,b))**0.5

    return dist