def sum_pairs(ints, s):
    l = []
    for i in ints:
        for c in l:
            if c + i == s:
                return [c, i]
        if i not in l:
            l.append(i)
    return None