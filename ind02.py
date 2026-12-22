def evaluate(*num, op="add"):
    if op == "add":
        return sum(num)
    elif op == "sub":
        index = 0
        sub = num[0]
        while index < len(num) - 1:
            sub -= num[index+1]
            index += 1
        return sub 
    elif op == "mul":
       index = 0
       mul = num[0]
       while index < len(num) - 1:
           mul *= num[index+1]
           index += 1
       return mul  
    elif op == "div":
        index = 0
        div = num[0]
        while index < len(num) - 1:
            div /= num[index+1]
            index += 1
        return div 
num = list(map(int, input("Введите последовательность чисел: ").split()))
x = input("Введите команду (add, sub, mul, div): ")
result = evaluate(*num, op=x)
print(result)