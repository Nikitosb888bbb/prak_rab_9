price = int(input('Введите стоимость услуги Ведьмака: '))
money = [25,10,5,1]
min_coins = 0

for coin_value in money:
    count = price // coin_value
    min_coins += count
    price %= coin_value
    if price == 0:
        break

print(f'Минимальное количество монет: {min_coins}')
