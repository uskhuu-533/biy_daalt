#Секунд => минут секунд
sec = int(input('Секунд:'))
minut = sec // 60
second = sec % 60
print(f'{minut}:{second}')