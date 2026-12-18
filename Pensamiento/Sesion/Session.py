from 

bucle=""

def iniciar_sesion():
    while buecle != "exit":
        usuario = input("Ingrese su nombre de usuario: ")
        contrasena = input("Ingrese su contraseña: ")

        # Aquí puedes agregar la lógica para verificar el usuario y la contraseña
        if verificar_credenciales(usuario, contrasena):
            print("Inicio de sesión exitoso.")
            blucle ="exit"
        else:
            print("Usuario o contraseña incorrectos. Intente nuevamente.")

def ofucarContraseña(Ncontra):
    for i in range(len(Ncontra)):
        m = leerSignos(i)
        Ncontra[i] = "*"

def leerSignos(int num):
    k = Archivo.read()
    lista = k.split()
    try:
        with open("Guardados.txt","r") as archivo:
            
    return k