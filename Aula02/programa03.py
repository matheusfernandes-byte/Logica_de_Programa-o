
#import tras uma biblioteca
import os

os.system("cls")
nome  = input("Digite o nome do aluno: ").title()
turma = input("Digite o nome da turma: ").upper()
nota1 = input("Digite o a primeira nota: ").replace(",",".")
nota2 = input("Digite o a segunda nota: ").replace(",",".")
nota3 = input("Digite o a terceira nota: ").replace(",",".")
nota4 = input("Digite o a quarta nota: ").replace(",",".")
nota5 = input("Digite o a quinta nota: ").replace(",",".")
"""
title= deixa as iniciais maiusculas
upper= deixa todas as palavras em maiusculo
replace= troca um  meio pelo outro     

os.system("cls")= limpa o terminal

input= da todos os seus resultados em string (texto)

estrutura de dados-- estudar antes da faculdade
"""
nota1 = float(nota1)
nota2 = float(nota2)
nota3 = float(nota3)
nota4 = float(nota4)
nota5 = float(nota5)

media = (nota1 + nota2 + nota3 + nota4 + nota5)/5

resultado = None

if media>=7:
    resultado = "Aprovado"
elif media>=5:
    resultado = "Recuperação"
else:
    resultado = "Reprovado"

os.system("cls")
print(30*"-","Boletim escolar", 30*"-")
print("Nome do aluno:", nome," | Turma: ",turma)
print("Nota1: ",nota1)
print("Nota2: ",nota2)
print("Nota3: ",nota3)
print("Nota4: ",nota4)
print("Nota5: ",nota5)
print(70*"=")
print("Media:", media)
print("Situação: ",resultado)
