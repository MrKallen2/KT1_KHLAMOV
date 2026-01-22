# чтение ввода до строки "end"
skipped = 0
total_sum = 0
stopped_by_negative = "no"

while True:
    line = input().strip()

    if line == "end":
        break

    # делаем в число
    num = int(line)

    # проверяем отрицательное число
    if num < 0:
        stopped_by_negative = "yes"
        break

    # проверяем кратность 3
    if num % 3 == 0:
        skipped += 1
        continue

    # если не кратно 3 и не отрицательное то суммируем
    total_sum += num

# вывод результатов
print(f"Sum: {total_sum}")
print(f"Skipped: {skipped}")
print(f"StoppedByNegative: {stopped_by_negative}")