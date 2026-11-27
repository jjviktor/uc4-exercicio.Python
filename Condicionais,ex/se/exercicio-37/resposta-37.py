user = input("Insira seu cargo  (Administrador, Supervisor ou Operador) ")
status = input("Status da conta")

if status == "Ativa":
    if user == "Administrador":
         print(" acesso total.")
    elif user == "Supervisor":
         print("acesso gerencial.")
    else:
         print("acesso operacional.")

if status == "Bloqueada":
     print("acesso foi negado.")

 