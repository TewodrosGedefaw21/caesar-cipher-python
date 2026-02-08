letters=list("abcdefghijklmnopqrstuvwxyz")
chars = list(" 0123456789@#$%&*!?_-" )

def encryption():
    plain_text=input('enter plain text:  ').lower()
    key=int(input('enter key:  '))
    new_plain_text=plain_text.lower()
    encrypted_text=''
    for i in plain_text:
        if i in letters:
            new_index=(letters.index(i) +key)%26
            new_letter=letters[new_index]
            encrypted_text+=new_letter
        elif i in chars:
            encrypted_text+=i
        else:
            print('not in supported characters ')
            print(letters+chars)
    return encrypted_text

def decryption():
    cipher_text=input('enter cipher text:  ').lower()
    key=int(input('enter key:  '))
    new_cipher_text=cipher_text.lower()
    decrypted_text=''
    for i in cipher_text:
        if i in letters:
            new_index=(letters.index(i) - key +26)%26
            new_letter=letters[new_index]
            decrypted_text+=new_letter
        elif i in chars:
            decrypted_text+=i
        else:
            print('not in supported characters ')
            print(letters+chars)
    return decrypted_text

print('hi! what do you want to do encryption or decryption?')
yes=True
while(yes==True):
    try:
        print('1.encryption        2.decryption')
        choice=int(input('choose: '))
        if choice==1:
            print('encrypted text :  ',encryption())
        elif choice==2:
            print('decrypted text:  ',decryption())
        else:
            print('incorect choise')
        print('do you want to continue?')
        print('1.yes      2.no')
        yes_or_no=int(input('choose:  '))
        if yes_or_no==1:
            yes=True
        elif yes_or_no==2:
            yes=False
        else:
            print('incorect choise')
    except:
        print("you need to enter 1 or 2")