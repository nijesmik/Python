def ft_filter(function, iterable): # -> iterator
    if function is None:
        return (i for i in iterable if i)

    return (i for i in iterable if function(i))
