import modulo as ma

if __name__=='__main__':
    while True:
        print("Calculadora")
        print("1.Somar")
        print("2.subtrair")
        print("3.multiplicar")
        print("4.dividir")
        print("5.Limpar terminal")

        opcao = input('digite a opção desejada: ')
        match opcao:
            case '1':
                print(5*"-", "Soma")
                num1  = int(input('Digite outro número: '))
                num2 = int(input("Digite outro número para a soma: "))
                result = ma.soma(num1, num2)
                print(f'Resultado: {result}')
                break

            case '2':
                 print(5*"-", "subtração")
                 num1  = int(input('Digite outro número: '))
                 num2 = int(input("Digite outro número para a subtração: "))
                 result = ma.sub(num1, num2)
                 print(f'Resultado: {result}')
                 break
    
            case '3':
                 print(5*"-", "Multiplicação")
                 num1  = int(input('Digite outro número: '))
                 num2 = int(input("Digite outro número para a multiplicação: "))
                 result = ma.multiplicacao(num1, num2)
                 print(f'Resultado: {result}')
                 break
    
            case '4':
                 print(5*"-", "Divisão")
                 num1  = int(input('Digite outro número: '))
                 num2 = int(input("Digite outro número para a divisão: "))
                 result = ma.divisao(num1, num2)
                 print(f'Resultado: {result}')
                 break

            case '5':
                ma.limpa_terminal()
                break

            case _ :
                print("Opção inválida!")
            