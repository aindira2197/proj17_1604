import random

num = random.randint(1, 5)

guess = int(input("Top (1-5): "))

if guess == num:
    print("Yutding 🎉")
else:
    print("Yutqazding, son:", num)
