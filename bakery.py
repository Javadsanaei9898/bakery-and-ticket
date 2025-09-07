print('barbari = 3$')
print('lavash = 5$')
print('sangak = 10$')
print('tafton = 7$')
print('lobnani = 11$')
print('choose your bread with numbers: ')
print('barbari : 1')
print('lavash  : 2')
print('sangak  : 3')
print('tafton  : 4')
print('lobnani : 5')
print('if you dont want more breads enter [no]')

total_1 = 0
total_2 = 0
total_3 = 0
total_4 = 0
total_5 = 0

switch = 0
choose = ''

while choose != 'no':
    if switch == 0:
        choose = input('enter your bread: ')
    else:
        choose = input('please enter your next item ')
    
    while choose != '1' and choose != '2' and choose != '3' and choose != '4' and choose != '5':
        if choose == 'no':
            break
    if choose == 'no':
        break
    customer = int(input(f"how many did you get? "))

    if choose == "1":
        total_1 = 3 * customer + total_1
        print(f"total is {total_1}")

    elif choose == "2":
        total_2 = 5 * customer + total_2
        print(f"total is {total_2}")

    elif choose == "3":
        total_3 = 10 * customer + total_3
        print(f"total is {total_3}")

    elif choose == "4":
        total_4 = 7 * customer + total_4
        print(f"total is {total_4}")

    elif choose == "5":
        total_5 = 11 * customer + total_5
        print(f"total is {total_5}")

    total = total_1 + total_2 + total_3 + total_4 + total_5

    print("your items have been entered")
    switch = 1

print(f"so your total is {total}$")