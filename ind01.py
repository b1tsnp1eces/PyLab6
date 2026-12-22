def sortdata(alldata):
    return sorted(alldata, key=lambda z: z["number"])
def selectdata(alldata, find):
    return [
    data for data in alldata
    if data["name"] == find
]
y = int(input("Введите 1 чтобы добавить информацию: "))
alldata = []
while y == 1:
    num = input("Введите номер заказа: ")
    name = input("Введите название заказчика: ")
    sum = input("Введите сумму заказа: ")
    data = {"number" : num, "name" : name, "sum" : sum}
    alldata.append(data)
    y = int(input("Введите 1 чтобы добавить информацию: "))
result = sortdata(alldata)
print(f"Записи упорядоченные по номеру заказа: {result}")
find = input("Введите название искомого заказчика: ")
selected = selectdata(alldata, find)
print(f"Все заказы указанного заказчика: {selected}")