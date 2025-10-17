word=input("enter a string :")
is_palindrome=True
for i in range(len(word)//2):
    if word[i] != word[-i-1]:
        is_palindrome=False
        break
if is_palindrome:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")