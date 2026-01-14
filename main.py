name = input('what is your name? ')
print('hello', name, 'welcome!')
age = int(input('how old are you? '))
print('your age is', age)
if age >= 18:
     print(f'{name}, you are adult, you can register') 
else:
     print(f'{name}, you are under 18') 
