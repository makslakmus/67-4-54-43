# Ввод N
n = int(input())

# Ввод массива чисел через пробел
arr = list(map(int, input().split()))

# Проверка (опционально)
if len(arr) != n:
    print(f"Ошибка: введено {len(arr)} чисел вместо {n}")
else:
    # Выполняем циклический сдвиг вправо
    if n > 0:
        result = [arr[-1]] + arr[:-1]
        print(" ".join(map(str, result)))