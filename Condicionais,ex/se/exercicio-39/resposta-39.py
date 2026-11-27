num1 = int(input("coloca um numero ai mermão"))
num2 = int(input("coloca outro numero ai mermão"))
opera_a_dor = input("coloca um operador ai tambem")

match opera_a_dor:
    case "+":
        print(num1 + num2)

    case "-": 
        print(num1 - num2)
        
    case "*":
        print(num1 * num2)

    case "/":
        print(num1 / num2)