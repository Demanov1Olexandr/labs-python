def sum_plus(*args, **kwargs):
    total = 0
    start = kwargs['start'] if 'start' in kwargs else 0
    ignore_neg = kwargs['ignore_neg'] if 'ignore_neg' in kwargs else False

    for num in args:
        if ignore_neg and num < 0:
            continue
        total += num

    print(total + start)