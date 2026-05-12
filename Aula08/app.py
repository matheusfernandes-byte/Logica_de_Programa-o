"""
Na função sempre vai com parenteses, e oque vai dentro "variavel", agora e chamada de parametro.
python tem a linguagem menos intutiva ---- def nome_função():
                                                print('Olá, mundo')

"""
#função com parametro
# def funcao_segundo_grau(a, b, c):
#     return a, b, c

# #chamando a função e armazenando o valor em uma variavel 
# x = funcao_segundo_grau(1, 2, 3)
# print(x)

"""
* Nomeclatura de função:
- não pode ter o nome de 'função'
- 
"""

"""def soma(a,b):
    resultado = a + b
    return resultado""

""num1 = int(input('Digite um número qualquer: '))
num2 = int(input('digite um número qualquer: '))

resultado = soma(num1, num2)
print(resultado)"""

"""def mostrar_msg():
    print('Olá mundo das funções!')

mostrar_msg()


def mostrar_saudacao(nome):
    print(f'Olá {nome}, seja bem-vindo!')

mostrar_saudacao('Matheus')"""

#função recursiva
import os 

# def fatorial(n):
#     return 1 if n == 0 else n * fatorial(n-1)

#função lambda
somar = lambda x, y: x + y 
limpar = lambda: os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    try:
        x = int(input("Informe o valor de x: "))
        y = int(input("Informe o valor de y: "))
        result = somar(x, y)

        limpar()
        print(f'o resultado da soma é {result}.')
    except Exception as e:
        print(f'Não foi possível somar. {e}.')