import random
p="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
password_length=12
password=''.join(random.choices(p,k=password_length)) # choices ke andar p aur fir k se length assign karake hoga bas
print(password)
