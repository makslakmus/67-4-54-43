# Ввод данных
print("Введите максимальную грузоподъемность лодки:")
m = int(input())

print("Введите количество рыбаков:")
n = int(input())

weights = []
print("Введите вес каждого рыбака:")
for i in range(n):
    weights.append(int(input()))

# Алгоритм
weights.sort()
left, right = 0, n - 1
boats = 0

while left <= right:
    if left < right and weights[left] + weights[right] <= m:
        left += 1
        right -= 1
    else:
        right -= 1
    boats += 1

print("Минимальное количество лодок:", boats)