size=input("what size pizza do you want S/M/L ?: ")
bill=0
if size=='s'or size=='S':
    bill=bill+100
    print("small pizza price is 100")
elif size=='m' or size=='M':
    bill=bill+200
    print("medium pizza price is 200")
elif size=='l' or size== 'L':
    bill=bill+250
    print("large pizza price is 300")

add_pepperoni=input("add pepperoni on pizza? (Y/N) ")
if add_pepperoni=='Y' or add_pepperoni=='y':
    if size=='s'or size=='S':
        bill=bill+20
    elif size=='m'or size=='M':
        bill=bill+50
    else:
        bill=bill+80
extra_cheese=input("add extra cheese on pizza? (Y/N) ")
if extra_cheese=='Y' or extra_cheese=='y':
    if size=='s'or size=='S':
        bill=bill+35
    else:
        bill=bill+75
print(f"pizza price is {bill}")
