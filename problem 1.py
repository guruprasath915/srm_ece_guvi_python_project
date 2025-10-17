input=input("enter a single charactrer :")
if len(input)==1:
    if input.isalpha():
        print(f"{input} is an alphabet")
    elif input.isdigit():
        print(f"{input} is an digit")
    else:
        print(f"{input} is an special characteer")
else:
    print("please enter a single character")
    