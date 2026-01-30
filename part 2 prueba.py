import random
import os
import pyqrcode

UserAdmin="admin"
PasswordAdmin="123"

DetalleCompra=[[],[],[],[],[],[],[]]

def login():
    while True:
        user=input("Ingrese su usuario: ")
        password=input("Ingrese su contraseña: ")
        if user==UserAdmin and password==PasswordAdmin:
            return True
        
        print("COntraseña incorrecta")
def menu():
    print("------------------------------MENU DE OPCIONES-------------------------------")
    print("1. Registrar")
    print("2. Listar")
    print("3. Detalle")
    print("4. Salir")
    return int(input("Ingrese la opcion: "))
def registrar():
    print("Ingrese los datos")
    nombre=input("Nombre: ")
    apellido=input("Apellido: ")
    telefono=input("Telefono: ")
    correo=input("Correo: ")
    direccion=input("Direccion: ")
    DetalleCompra[0].append(nombre)
    DetalleCompra[1].append(apellido)
    DetalleCompra[2].append(telefono)
    DetalleCompra[3].append(correo)
    DetalleCompra[4].append(direccion)
    DetalleCompra[5].append(random.randrange(100,999))
    print("Seleccione el paquete: ")
    print("1. Basico")
    print("2. Premium")
    print("3. VIP")
    print("4. Gold")
    opcion=int(input("Escoja la opçion: "))
    if opcion==1:
        DetalleCompra[6].append(500+(0.15*500))
    elif opcion==2:
        DetalleCompra[6].append(1000+(0.15*1000))
    elif opcion==3:
        DetalleCompra[6].append(1500+(0.15*1500))
    elif opcion==4:
        DetalleCompra[6].append(2000+(0.15*2000))
        
    print("Compra registrada de forma exitosa")



def listar(i):
    print("Daros de compra: ")
    print(f"nombre: {DetalleCompra[0][i]}")
    print(f"Apellido: {DetalleCompra[1][i]}")
    print(f"Telefono: {DetalleCompra[2][i]}")
    print(f"Direccion: {DetalleCompra[4][i]}")
    print(f"Codigo de compre: {DetalleCompra[5][i]}")
    print(f"correo: {DetalleCompra[3][i]}")
    print(f"Total a pagar: {DetalleCompra[6][i]}")
    PagoQr(i)

def PagoQr(i):
    textoPago=f"Datos del pago \n * Pago final ${DetalleCompra[6][i]}\n"
    codigo_QR=pyqrcode.create(textoPago)
    nombre_archivo="Codigo-QR_pago.png"
    codigo_QR.png(nombre_archivo,scale=8)
    print("Codigo QR creado de forma exitosa")

def Detalle():
    pass

def main():
    print("--------------------- SISTEMA DE GESTIO ------------------")
    login()
    opcion=menu()
    while opcion !=4:
        if opcion ==1:
            registrar()
        elif opcion==2:
            for i in range(len(DetalleCompra[0])):
                listar(i)
        elif opcion==3:
            Detalle()
        opcion=menu()

    print("Muchas gracias por usar el sistema")
main()