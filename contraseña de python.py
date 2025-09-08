import random
caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
long_de_contrasena = int(input("Ingrese la longitud de la contraseña"))
password = ""
for i in range(long_de_contrasena):
    password += random.choice(caracteres)
print("Su contraseña es:", password) 