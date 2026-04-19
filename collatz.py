def collatzfunction(limit):
    for i in range(1, limit):
        n = i
        while n > 1:
            if n % 2 == 0:
                n = n // 2
            else:
                n = 3 * n + 1
    return True

limit = 1000000
if collatzfunction(limit):
    print(f"Hat geklappt :)")