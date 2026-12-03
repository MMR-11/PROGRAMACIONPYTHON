aciertos=0
errores=""
password="9aA*48#3"
if int(password[0])>=1 and int(password[0])<5:
    aciertos +=1
else:
    errores="errores en caracter 1"
if password[1].islower:
    aciertos+=1
else:
    errores=errores+"error en caracter 2"
if aciertos==2:
    