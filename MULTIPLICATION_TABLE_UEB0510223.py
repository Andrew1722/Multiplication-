def multiplication_table(n):
    for i in range(1,15):
        print(f"{n}x{i}={n*i}")
        num=int(input("enter a number:"))
        multiplication_table(num)