cargo = input("Insira seu cargo. " )
temp = input("Insira seu tempo de empresa " )

if cargo == "Administrativo":
    if temp >= 5:
        print("pode receber promoção.")
    else:
        print(" ainda não está apto.")

elif cargo == "Operacional":
    if temp >= 3:
        print("pode receber promoção.")
    else:
        print ("ainda não está apto.")
else:
    print("cargo informado inválido")



    



