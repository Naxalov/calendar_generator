# Month
# Mo Tu We Th Fr Sa Su
#  1  2  3  4  5  6  7
#  8  9 10 11 12 13 14
# 15 16 17 18 19 20 21
# 22 23 24 25 26 27 28
# 29 30 31

# Month
# Mo Tu We Th Fr Sa Su

print("Month")
print("Mo Tu We Th Fr Sa Su")
for i in range(31):
    if i % 7 ==0:
        print()
    if i < 9:
        print(' ', end='')
    print(i+1, end=' ')