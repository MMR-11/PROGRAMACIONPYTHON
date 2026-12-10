aciertos=0
errores=""
password=input("""introduce una contraseña de 
8 caracteres donde el primero sea entre el 1 y el 5, que el segundo
sea minúscula, que el tercero sea mayúscula, que el cuarto sea *,_,@,
que el quinto sea minúscula, que el sexto sea entre el 6 y el 9,
que el séptimo sea &,/,# y que el octavo sea menor o igual que 5:""")

caracterespassword=len(password)
if caracterespassword==8:
    if int(password[0])>=1 and int(password[0])<=5:
        aciertos +=1
    else:
        errores="error en caracter 1"
    if password[1].islower():
        aciertos+=1
    else:
        errores=errores+"error en caracter 2"
    if password[2].isupper():
        aciertos +=1
    else:
        errores=errores+"error en caracter 3"
    if password[3]== "*" or password[3]=="_" or password[3]== "@":
        aciertos +=1
    else: 
        errores=errores+"error en caracter 4"
    if password[4].islower():
        aciertos +=1
    else:
        errores=errores+"error en caracter 5"
    if int(password[5])>=6 and int(password[5])<=9:
        aciertos +=1
    else:
        errores=errores+"error en carcater 6"
    if password[6]== "&" or password[6]=="/" or password[6]=="#":
        aciertos +=1
    else: 
        errores=errores+"error en caracter 7"
    if int(password[7])<=5:
        aciertos +=1
    else:
        errores=errores+"error en el caracter 8"
    if aciertos==8:
        print("El format del PASSWORD és correcte")
    else:
        print(errores)
else:
    if caracterespassword==7:
        if int(password[0])>=1 and int(password[0])<=5:
            aciertos +=1
        else:
            errores="error en caracter 1"
        if password[1].islower():
            aciertos+=1
        else:
            errores=errores+"error en caracter 2"
        if password[2].isupper():
            aciertos +=1
        else:
            errores=errores+"error en caracter 3"
        if password[3]== "*" or password[3]=="_" or password[3]== "@":
            aciertos +=1
        else: 
            errores=errores+"error en caracter 4"
        if password[4].islower():
            aciertos +=1
        else:
            errores=errores+"error en caracter 5"
        if int(password[5])>=6 and int(password[5])<=9:
            aciertos +=1
        else:
            errores=errores+"error en carcater 6"
        if password[6]== "&" or password[6]=="/" or password[6]=="#":
            aciertos +=1
        else: 
            errores=errores+"error en caracter 7"
        if aciertos==7:
            print("El format del PASSWORD és correcte")
        else:
            print(errores)
    else:
        if caracterespassword==6:
            if int(password[0])>=1 and int(password[0])<=5:
                aciertos +=1
            else:
                errores="error en caracter 1"
            if password[1].islower():
                aciertos+=1
            else:
                errores=errores+"error en caracter 2"
            if password[2].isupper():
                aciertos +=1
            else:
                errores=errores+"error en caracter 3"
            if password[3]== "*" or password[3]=="_" or password[3]== "@":
                aciertos +=1
            else: 
                errores=errores+"error en caracter 4"
            if password[4].islower():
                aciertos +=1
            else:
                errores=errores+"error en caracter 5"
            if int(password[5])>=6 and int(password[5])<=9:
                aciertos +=1
            else:
                errores=errores+"error en carcater 6"
            if aciertos==6:
                print("El format del PASSWORD és correcte")
            else:
                print(errores)
        else:
            print ("Error, el password té una longitud de",caracterespassword,"carácters i no compleix els requisits")