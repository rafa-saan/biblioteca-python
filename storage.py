import sqlite3
from datetime import date
from models import Livro, Usuario, Emprestimo

DB_PATH = "biblioteca.db"


def inicializar_banco():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                codigo_livro INTEGER PRIMARY KEY,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                ano_de_publicacao INTEGER NOT NULL,
                editora TEXT NOT NULL,
                estoque INTEGER NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                matricula INTEGER PRIMARY KEY,
                nome_completo TEXT NOT NULL,
                curso TEXT NOT NULL,
                telefone TEXT NOT NULL,
                data_cadastro TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS emprestimos (
                codigo_emprestimo INTEGER PRIMARY KEY,
                matricula INTEGER NOT NULL,
                codigo_livro INTEGER NOT NULL,
                data_emprestimo TEXT NOT NULL,
                data_devolucao TEXT NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (matricula) REFERENCES usuarios(matricula),
                FOREIGN KEY (codigo_livro) REFERENCES livros(codigo_livro)
            )
        """)
        conn.commit()


def carregar_dados(livros, usuarios, emprestimos):
    inicializar_banco()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        # Carrega Livros
        cursor.execute("SELECT codigo_livro, titulo, autor, ano_de_publicacao, editora, estoque FROM livros")
        for row in cursor.fetchall():
            livros.append(Livro(*row))

        # Carrega Usuários
        cursor.execute("SELECT matricula, nome_completo, curso, telefone, data_cadastro FROM usuarios")
        for matricula, nome, curso, telefone, data_str in cursor.fetchall():
            usuario = Usuario(matricula, nome, curso, telefone)
            usuario.data_cadastro = date.fromisoformat(data_str)
            usuarios.append(usuario)

        # Carrega Empréstimos
        cursor.execute("SELECT codigo_emprestimo, matricula, codigo_livro, data_emprestimo, data_devolucao, status FROM emprestimos")
        for cod, matricula, cod_livro, data_emp_str, data_dev_str, status in cursor.fetchall():
            emp = Emprestimo(cod, matricula, cod_livro)
            emp.data_emprestimo = date.fromisoformat(data_emp_str)
            emp.data_devolucao = date.fromisoformat(data_dev_str)
            emp.status = status
            emprestimos.append(emp)


def salvar_dados(livros, usuarios, emprestimos):
    inicializar_banco()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        # Sincroniza as tabelas dentro de uma única transação
        cursor.execute("DELETE FROM emprestimos")
        cursor.execute("DELETE FROM livros")
        cursor.execute("DELETE FROM usuarios")

        cursor.executemany(
            "INSERT INTO livros VALUES (?, ?, ?, ?, ?, ?)",
            [(l.codigo_livro, l.titulo, l.autor, l.ano_de_publicacao, l.editora, l.estoque) for l in livros]
        )

        cursor.executemany(
            "INSERT INTO usuarios VALUES (?, ?, ?, ?, ?)",
            [(u.matricula, u.nome_completo, u.curso, u.telefone, u.data_cadastro.isoformat()) for u in usuarios]
        )

        cursor.executemany(
            "INSERT INTO emprestimos VALUES (?, ?, ?, ?, ?,?)",
            [(e.codigo_emprestimo, e.matricula, e.codigo_livro,e.data_emprestimo.isoformat(), e.data_devolucao.isoformat(), e.status) for e in emprestimos]
        )

        conn.commit()