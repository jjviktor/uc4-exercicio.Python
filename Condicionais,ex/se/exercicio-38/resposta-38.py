num = input("coloca um numero de 1 a 7 ai")

match num:
    case "1":
        print("Segunda")
    case "2":
        print("Terça")
    case "3":
        print("Quarta")
    case "4":
        print("Quinta")
    case "5":
        print("Sexta")
    case "6":
        print("Sabado")
    case "7":
        print("Domingo")
    case _:
        print("Dia invalido")