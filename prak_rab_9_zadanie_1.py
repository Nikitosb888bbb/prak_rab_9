n = (int(input('Введите натуральное число: ')))
nach_chislo = 1

while nach_chislo <= n:
    if (5<=nach_chislo<=9) or (17<=nach_chislo<=37) or (78<=nach_chislo<=87):
        nach_chislo += 1
        continue
    print(nach_chislo)
    nach_chislo += 1