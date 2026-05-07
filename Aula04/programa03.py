# calculadora com python





while True:
    print(30*"=", "Calculadora", 30*"=")
    num1 = int(input("Digite um número(este será o primeiro número que ira ser consideredo no calculo): "))
    num2 = int(input("Digite um outro número(este será o segundo número considerado na operação): "))
    print("1.soma --- (+)")
    print("1.subtração --- (-)")
    print("1.multiplicação --- (*)")
    print("1.divisão --- (/)")
    opcao = input('Digite a operação: (+,-,/*): ')

    match opcao:
        case '+':
            resultado = num1 + num2
            print(f'{num1} + {num2} = {resultado}')
            break
        case '-':
            resultado = num1 - num2
            print(f'{num1} - {num2} = {resultado}')
            break
        case '/':
            if num1 != 0 and num2 !=0:
                resultado = num1 / num2
                print(f'{num1} / {num2} = {resultado}')
            break
        case '*':
            resultado = num1 * num2
            print(f'{num1} * {num2} = {resultado}')
            break
        case _ :
            print("Digite um número valido")
