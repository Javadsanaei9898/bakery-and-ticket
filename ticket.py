import qrcode
import os

sometick = int(input('How many ticket you want? '))

for s in range(sometick):
    qrcode.make("...").save(f"{s}qr.png")

print(f'you buyed {sometick} tickets')

for a in range(sometick):
    check = input('enter your ticket path: ')
    if check == fr"./{a}qr.png":
        print(f'your ticket {check} has checked')
        os.remove(check)
