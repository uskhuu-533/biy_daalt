hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))
if mins >= 60:
    print('min should not be more than 60 minutes')
elif mins < 0 or hour < 0 or dura < 0:
    print('min, dura, hour should not be negative')
else:
    total = mins + dura

    hours = hour + total // 60
    minuts = total % 60

    hour1 = hours % 24

    print(f'{hour}:{mins} минут, Үйл ажиллагаа {dura} минут үргэлжилсэн бол {hour1}:{minuts} минутад дуусна.')