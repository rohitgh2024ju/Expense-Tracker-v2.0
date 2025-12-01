from datetime import date
import datetime

today = date.today()
print(today)

day = date(2026, 12, 20)
formatted = today.strftime("%d/%m/%Y")
print(formatted)

date_str = "25-03-2004"
converted = datetime.strptime(date_str, "%d-%m-%Y").date()
print(converted)