import random

digits =  '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'
elem_strange = 'il1Lo0O'
chars = ''

print('Сколько паролей сгенерировать?')
n = input()
while n.isdigit() == False:
    print('Сколько паролей сгенерировать? (число)')
    n = input() 

print('Длина одного пароля:')
ln = input()
while ln.isdigit() == False:
    print('Длина одного пароля (число)')
    ln = input()

print('Включать ли цифры 0123456789  ? (да/нет)')
isnum = input()
while True:
    if isnum.lower() == 'lf' or isnum.lower() == 'да':
        isnum = True
        break
    elif isnum.lower() == 'ytn' or isnum.lower() == 'нет':
        isnum = False
        break
    else:
        print('Включать ли цифры 0123456789  ? (да/нет)')
        isnum = input()
        
        
print('Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ  ? (да/нет)')
isSIMV = input()
while True:
    if isSIMV.lower() == 'lf' or isSIMV.lower() == 'да':
        isSIMV = True
        break
    elif isSIMV.lower() == 'ytn' or isSIMV.lower() == 'нет':
        isSIMV = False
        break
    else:
        print('Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ  ? (да/нет)')
        isSIMV = input()
        
        
print('Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz  ? (да/нет)')
issimv = input()
while True:
    if issimv.lower() == 'lf' or issimv.lower() == 'да':
        issimv = True
        break
    elif issimv.lower() == 'ytn' or issimv.lower() == 'нет':
        issimv = False
        break
    else:
        print('Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz  ? (да/нет)')
        issimv = input()


print('Включать ли символы !#$%&*+-=?@^  ? (да/нет)')
pnct = input()
while True:
    if pnct.lower() == 'lf' or pnct.lower() == 'да':
        pnct = True
        break
    elif pnct.lower() == 'ytn' or pnct.lower() == 'нет':
        pnct = False
        break
    else:
        print('Включать ли символы !#$%&*+-=?@^_  ? (да/нет)')
        pnct = input()


print('Исключать ли неоднозначные символы il1Lo0O  ? (да/нет)')
pnct_strange = input()
while True:
    if pnct_strange.lower() == 'lf' or pnct_strange.lower() == 'да':
        pnct_strange = True
        break
    elif pnct_strange.lower() == 'ytn' or pnct_strange.lower() == 'нет':
        pnct_strange = False
        break
    else:
        print('Исключать ли неоднозначные символы il1Lo0O  ? (да/нет)')
        pnct_strange = input()

if isnum:
    chars += digits
if issimv:
    chars += lowercase_letters
if isSIMV:
    chars += uppercase_letters
if pnct:
    chars += punctuation
if pnct_strange == False:
    chars += elem_strange


def generate_password(ln, chars):
    index = []
    random_password = ''
    for _ in range(int(ln)):
        index.append(random.randint(0, len(chars) - 1))
    for i in index:
        random_password += chars[i]
    return random_password

print('Готово, вот ваши пароли!') 
for i in range(int(n)):
    print(generate_password(ln, chars))