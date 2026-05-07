
import os

os.system("cls")

print(30*"-", "Boletim Escolar", 30*"-")

lista_notas = []
nome = input("Digite o nome do aluno: ").title()
curso = input("Digite o curso de formação: ").upper()

"""
while true = repetição infinita com oque esta dentro de sua identação    
"""
while True: 
    nota = input("Digite uma nota: ")
    nota = float(nota)
    lista_notas.append(nota)
    print(lista_notas)

    opcao = input("Deseja deseja adicionar mais notas? (s - sim) | (n - não): ").lower()

    if opcao == "s":
        continue
    elif opcao == "n":
        break
    else:
        print("Opção inválida!")

media = sum (lista_notas) / len (lista_notas)

print(media,"E a média das notas")