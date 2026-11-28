import datetime
import csv
import os
import itertools

# Classe de livro para armazenar informações sobre cada livro
class Livro:
    _contador_id = itertools.count(1)  # Contador para gerar IDs únicos
    def __init__(self, nome, autores, ano, editora, data_aquisiçao, paginas):
        self.id = next(self._contador_id)
        self.nome = nome
        self.autores = autores
        self.ano = ano
        self.editora = editora
        self.data_aquisiçao = data_aquisiçao
        self.paginas = paginas

# Função para cadastrar um novo livro
def cadastrar_livro():
    id = None  # O ID será gerado automaticamente
    nome = input("Digite o nome do livro: ")
    autores = input("Digite os autores do livro: ")
    ano = input("Digite o ano de publicação do livro: ")
    editora = input("Digite a editora do livro: ")
    data_aquisiçao = datetime.datetime.strptime(input("Digite a data de aquisição (mm/aaaa): "), "%m/%Y")
    paginas = int(input("Digite o número de páginas do livro: "))

    novo_livro = Livro(id, nome, autores, ano, editora, data_aquisiçao, paginas)

    arquivo_existe = os.path.exists("dados/livros.csv")
    with open("dados/livros.csv", "a", encoding="utf-8", newline="") as csvfile:
        escritor = csv.writer(csvfile)
        if not arquivo_existe:
            escritor.writerow(["ID", "Nome", "Autores", "Ano", "Editora", "Data de Aquisição", "Páginas"])
        escritor.writerow([novo_livro.id, novo_livro.nome, novo_livro.autores, novo_livro.ano, novo_livro.editora, novo_livro.data_aquisiçao, novo_livro.paginas])
    print("Livro cadastrado com sucesso!")
    
livro = cadastrar_livro()