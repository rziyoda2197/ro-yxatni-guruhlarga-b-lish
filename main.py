def guruhlarga_bo'lish(ro'yxat, size):
    return [ro'yxat[i:i + size] for i in range(0, len(ro'yxat), size)]

# Misol:
ro'yxat = [1, 2, 3, 4, 5, 6]
size = 2
print(guruhlarga_bo'lish(ro'yxat, size))  # Chiqaradi: [[1, 2], [3, 4], [5, 6]]
