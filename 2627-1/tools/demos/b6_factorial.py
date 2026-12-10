def factorial(n, sau=0):
    print("  " * sau + f"factorial({n})")
    if n == 0:
        kq = 1                                  # trường hợp cơ sở
    else:
        kq = n * factorial(n - 1, sau + 1)      # bài toán nhỏ hơn
    print("  " * sau + f"-> trả về {kq}")
    return kq

factorial(4)