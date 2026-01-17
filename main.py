# Month
# Mo Tu We Th Fr Sa Su
#    1  2  3  4  5  6
# 7  8  9 10 11 12 13
# 14 15 16 17 18 19 20
# 21 22 23 24 25 26 27
# 28 29 30
import datetime
current_date = datetime.datetime.now()
first_day = current_date.replace(day=1).weekday()  # 0=Monday, 6=Sunday
end_of_month = {
    "December":31,
    "January":31,
    "February":29,
    "March":31,
    "April":30,
    "May":31,
    "June":30,
    "July":31,
    "August":31,
    "September":30,
    "October":31,
    "November":30
}

print("Month")
print("Mo Tu We Th Fr Sa Su")
for i in range(1, days_in_month+1):
    day_of_week = (first_day + i - 1) % 7
    if i == 1:
        print('   ' * first_day, end='')
    if day_of_week == 0 and i != 1:
        print()
    print(f"{i:2}", end=' ')
