def top_n(items, n):
    """Return the top n items in an array, in descending order
    Args:
        items (list): list or array-like object
        n (int): number of items to return

    Returns:
        list: top n items, in descending order

    Egs:
    >>> top_n([8, 3, 2, 7, 4], 3)
    [8, 7, 4]
    """

    # get last n items
    top_n = items[-n:]

    # return in descending order
    return top_n[::-1]


    
    