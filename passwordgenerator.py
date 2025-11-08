import random
p="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
password_length=12
password=''.join(random.choices(p,k=password_length))
print(password)
