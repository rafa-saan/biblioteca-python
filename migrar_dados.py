import json
import os
from datetime import date
from models import Livro, Usuario, Emprestimo
from storage import salvar_dados


def carregar_json(caminho):
    if not os.path.exists(caminho):
        print(f"Aviso: arquivo '{caminho}' não encontrado. Pulando...")
        return []
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def migrar():
    livros = []
    usuarios = []
    emprestimos = []

    # 1. Lê livros.json
    for item in carregar_json("livros.json"):
        livros.append(Livro(
            item["codigo_livro"],
            item["titulo"],
            item["autor"],
            item["ano_de_publicacao"],
            item["editora"],
            item["estoque"]
        ))

    # 2. Lê usuarios.json
    for item in carregar_json("usuarios.json"):
        u = Usuario(
            item["matricula"],
            item["nome_completo"],
            item["curso"],
            item["telefone"]
        )
        if "data_cadastro" in item:
            u.data_cadastro = date.fromisoformat(item["data_cadastro"])
        usuarios.append(u)

    # 3. Lê emprestimos.json
    for item in carregar_json("emprestimos.json"):
        e = Emprestimo(
            item["codigo_emprestimo"],
            item["matricula"],
            item["codigo_livro"]
        )
        if "data_emprestimo" in item:
            e.data_emprestimo = date.fromisoformat(item["data_emprestimo"])
        if "data_devolucao" in item:
            e.data_devolucao = date.fromisoformat(item["data_devolucao"])
        e.status = item.get("status", "Ativo")
        emprestimos.append(e)

    # 4. Grava tudo no SQLite usando o novo storage.py
    salvar_dados(livros, usuarios, emprestimos)
    print(f"Migração concluída! {len(livros)} livros, {len(usuarios)} usuários e {len(emprestimos)} empréstimos importados.")


if __name__ == "__main__":
    migrar()