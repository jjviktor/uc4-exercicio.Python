#Elegibilidade para votar
#Peça o ano de nascimento de uma pessoa, clacule a idade aproximma e infrome se o voto para est3e ano é proibido, opcional ou obrigatorio;
ano_nascimento = int(input("Digite o ano de nascimento: "))
idade = 2023 - ano_nascimento

if idade < 16:
    print("Voto proibido.")
elif 16 <= idade < 18 or idade >= 70:
    print("Voto opcional.")
else:
    print("Voto obrigatório.")