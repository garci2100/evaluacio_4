dict_usuarios=[{"nombre":"Vicente","sexo":"M","contraseña":"1234qwer"}]
a=True
tiene_espacio=True
tiene_letra=False
tiene_numero=False

while a:
    print("""MENU PRINCIPAL
1.- Ingresar usuario.
2.- Buscar usuario.
3.- Eliminar usuario.
4.- Salir.""")
    try:
        opc=int(input("Ingrese opción:"))
    except ValueError:
        print("Ingrse un numero entero")
    else:
        if opc == 1:
            nuevo_nombre=input("Ingrese nombre de usuario:")
            exite=False
            for usuar in dict_usuarios:
                if usuar["nombre"]== nuevo_nombre:
                    exite=True
                    break
                if exite:
                    print("el usuario ya existe")
                else:
                   b=True
                   while b:
                      s=input("Ingrese sexo:").upper()
                      if s == "M" or s == "F":
                         b=False
                      else:
                         print("Debe ingresar M o F solamente. Intente de nuevo.")
                   cont=input("Ingrese contraseña:")
                   largo_valido = len(cont) >= 8
                   sin_espacios = " " not in cont
                   tiene_alpha = False
                   tiene_digit = False
                   for c in cont:
                    if c.isalpha():
                     tiene_alpha = True
                    elif c.isdigit():
                     tiene_digit = True
                    if largo_valido and sin_espacios and tiene_alpha and tiene_digit:
                     print("contraseña valida")
                     print("Usuario ingresado con exito!!")
                     break
                   else:
                    print("contraseña no valida.")

        elif opc== 2:
            buscar=input("Ingrese usuario a buscar:")
            existe=False
            for usuario in dict_usuarios:
               bus_nombre=usuario["nombre"]==buscar
               if buscar:
                  print(f"El sexo del usuario es {dict_usuarios["sexo"]} y la contraseña es: {dict_usuarios["contraseña"]}" )
        elif opc== 3:
            eliminar=input("Ingrese usuario a buscar:")
            del dict_usuarios[eliminar]
        elif opc==4:
            print("Programa terminado...")
            a=False
        else:
            print("Debe ingresar una opción válida!!")
        