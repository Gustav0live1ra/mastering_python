def order_weight(strng):
    arr = list(strng.split(" "))
    lst = []
    s = 0
    for n in arr:
        s=0
        for i in n:
            i = int(i)
            s+=i
        lst.append(s)
    lst = sorted(lst)
    print(lst)
    tam = len(arr)
    for c in range(tam):
        s=0
        for i in n:
            i = int(i)
            s+=i
        
        v = arr[c]
        arr.remove(arr[c])
        arr.insert(lst.index(s),v)

    return " ".join(map(str,arr))

print(order_weight("34 86 99 21"))