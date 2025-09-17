print(" ---   Guess the Secret Number  --- ")
secret_number=7
while True:
    num=input("enter secret number:")
    if not num.isdigit():
        print("enter valid input")
        continue
    elif int(num)==secret_number:
        print("you got it")
        break
    else:
        print("try again")
    