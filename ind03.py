def to_binary(n):
    b = ''
    while n > 0:
       b += str(n % 2)
       n = n // 2
    return b
n = int(input("Введите число: "))
result = to_binary(n)
print(f"Число в двоичной системе: {result}")