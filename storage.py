import json
from models import Livro, Usuario, Emprestimo
from datetime import date
import os
import shutil

def fazer_backup():
    os.makedirs("backups", exist_ok=True)
if os.path.exists("livros.json"):
    shutil.copy("livros.json", "backups/livros_backup.json")
if os.path.exists("usuarios.json"):
    shutil.copy("usuarios.json", "backups/usuarios_backup.json")
if os.path.exists("emprestimos.json"):
    shutil.copy("emprestimos.json", "backups/emprestimos_backup.json")

def salvar_dados(livros, usuarios, emprestimos):
    fazer_backup()
    
    dados_livros = []
    for livro in livros:
        dados_livros.append(livro.to_dict())

    with open("livros.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados_livros, arquivo, indent=4, ensure_ascii=False)

    dados_usuarios = []
    for usuario in usuarios:
        dados_usuarios.append(usuario.to_dict())
    
    with open("usuarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados_usuarios, arquivo, indent=4, ensure_ascii=False)

    dados_emprestimos = []
    for emprestimo in emprestimos:
        dados_emprestimos.append(emprestimo.to_dict())
    
    with open("emprestimos.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados_emprestimos, arquivo, indent=4, ensure_ascii=False)


def carregar_dados(livros, usuarios, emprestimos):
    try:
        with open("livros.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for item in dados:
                livro = Livro(
                    item["codigo_livro"],
                    item["titulo"],
                    item["autor"],
                    item["ano_de_publicacao"],
                    item["editora"],
                    item["estoque"]  
                )
                livros.append(livro)
    except FileNotFoundError:
        pass

    try:
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for item in dados:
                usuario = Usuario(
                    item["matricula"],
                    item["nome_completo"],
                    item["curso"],
                    item["telefone"],
                    date.fromisoformat(item["data_cadastro"]), 
                )
                usuarios.append(usuario)
    except FileNotFoundError:
        pass

    try:
        with open("emprestimos.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for item in dados:
                emprestimo = Emprestimo(
                    item["codigo_emprestimo"],
                    item["matricula"],
                    item["codigo_livro"],
                    date.fromisoformat(item["data_emprestimo"]),
                    date.fromisoformat(item["data_devolucao"]),
                    item["status"]  
                )
                emprestimos.append(emprestimo)
    except FileNotFoundError:
        pass

