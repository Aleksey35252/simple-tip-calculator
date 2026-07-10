bill = int(input("Введите сумму счета в кафе(например, 1000):"))
tip_percent = int(input("Какой процент чаевых хотите оставить (например, 10 или 15: )"))

tip_amount = bill * tip_percent / 100

total = bill + tip_amount

print("Размер чаевых", tip_amount)
print("Итого к оплате:", total)

if tip_amount > 500:
	print("Ого, да вы щедрый клиент!")
else:
	print("Спасибо за заказ!")