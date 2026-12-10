def merge_sort(a, sau=0):
    if len(a) <= 1:
        return a
    giua = len(a) // 2
    trai = merge_sort(a[:giua], sau + 1)       # chia
    phai = merge_sort(a[giua:], sau + 1)
    kq, i, j = [], 0, 0
    while i < len(trai) and j < len(phai):     # trộn hai nửa đã sắp xếp
        if trai[i] <= phai[j]:
            kq.append(trai[i]); i += 1
        else:
            kq.append(phai[j]); j += 1
    kq += trai[i:] + phai[j:]
    print("  " * sau + f"trộn {trai} + {phai} -> {kq}")
    return kq

print(merge_sort([8, 3, 5, 1, 9, 2, 6, 4]))