"""
    Manipulação de arquivo: Percorrer os meus diretorios, encotrar o arquivo passar o comando de abertura de arquivos
    passar comando de ação 

    sinraxe base

    arquivo = open('arquivo.txt', 'modo')

    modos de ação:
        *-"r" : fazer a leitura do que tem dentro do arquivo
        *-"w" : escrita(sobrescreve oque tem dentro do conteudo antigo)
        *-"a" : adiciona conteudo 
        -"x" : criar um arquivo 
        -"b" : arquivo binarios 
        -"t" : usada para textos 

    * -- mais utilizado 
    
(j{son} possui a mesma estrutura de uma lista).   
principal uso do j{son}, esta no transporte de dados.
Sua arquitetura e a mesma de um dicionario
"""

# Criando e escrevendo arquivo
arquivo = open("primeiro arquivo.txt", "w")
arquivo.write("Ola mundo!, meu primeiro arquivo")
arquivo.close()

# #lendo arquivo
# arquivo = open("primeiro_arquivo.txt","r")
# conteudo = arquivo.read()
# print(conteudo)
# arquivo.close()

# # #aplicando boa pratica
# with open("Primeiro_arquivo.txt", "r") as arquivo:
#     conteudo = arquivo.read()
#     print(conteudo)

# #arquivo com multiplas escolhas 
# with open("aluno.txt", "a") as arquivo:
#     arquivo.write("Ana\n")
#     arquivo.write("Bruna\n")
#     arquivo.write("João\n")
#     arquivo.write("Lucas\n")
#     arquivo.write("Gomes\n")
#     arquivo.write("Karuthon\n")

# #lendo linha a linha
# with open("aluno.txt") as arquivo:
#     for linha in arquivo:
#         print(linha)

# #usando a lista para escrever arquivos
# frutas = ['pera', 'abacaxi', 'melancia', 'manga', 'caju']

# with open("frutas.txt", "w") as arquivo:
#     for f in frutas:
#         arquivo.write(f + "\n")

# #converter o arquivo em lista 
# with open("frutas.txt", "r") as arquivo:
#     linhas = arquivo.readlines()

# print(type(linhas))
# print(linhas)

# #limpar a quebra de linha

# with open("frutas.txt", "r") as arquivo:
#     for linha in arquivo:
#         print(linha.strip())

    
# #exemplo para cadastro

# while True:
#     nome = input("digite o seu nome: ").title()

#     with open("Cadastro.txt", "a") as arquivo:
#         arquivo.write(nome + "\n")

#     sair = input("Deseja sair do sistema?: (s|n)").lower()

#     if sair == "s":
#         break


