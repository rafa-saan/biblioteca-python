from datetime import date
from datetime import timedelta

class Livro:
    def __init__(self, codigo_livro, titulo, autor, ano_de_publicacao, editora, estoque):
        self.codigo_livro = codigo_livro
        self.titulo = titulo
        self.autor = autor
        self.ano_de_publicacao = ano_de_publicacao
        self.editora = editora
        self.estoque = estoque

    def  to_dict(self):
        return { 
            "codigo_livro": self.codigo_livro,
            "titulo": self.titulo,
            "autor": self.autor,
            "ano_de_publicacao": self.ano_de_publicacao,
            "editora": self.editora,
            "estoque": self.estoque
        }
        

    def emprestar_livro(self, quantidade):
        if self.estoque >= int(quantidade):
            self.estoque = self.estoque - int(quantidade)
            return True
        else :
            return False
    def disponibilidade_livro(self):
        if self.estoque == 0:
            status = "Indisponivel" 
            return status
        elif self.estoque > 0:
            status = "Disponivel"
            return status


    def devolver_livro(self, quantidade):
        self.estoque = self.estoque + int(quantidade)

class Usuario:
    def __init__(self, matricula, nome_completo, curso, telefone, data_cadastro=None):
        self.matricula = matricula
        self.nome_completo = nome_completo
        self.curso = curso
        self.telefone = telefone
        self.data_cadastro = data_cadastro if data_cadastro else date.today()

    def to_dict(self):
        return {
            "matricula": self.matricula,
            "nome_completo": self.nome_completo,
            "curso": self.curso,
            "telefone": self.telefone,
            "data_cadastro": self.data_cadastro.isoformat()
        }

class Emprestimo:
    def __init__(self, codigo_emprestimo, matricula, codigo_livro, data_emprestimo=None, data_devolucao=None, status="Ativo"):
        self.codigo_emprestimo = codigo_emprestimo
        self.matricula = matricula
        self.codigo_livro = codigo_livro
        self.data_emprestimo = data_emprestimo if data_emprestimo else date.today()
        self.data_devolucao = data_devolucao if data_devolucao else self.data_emprestimo + timedelta(days=7)
        self.status = status

    def to_dict(self):
        return {
            "codigo_emprestimo": self.codigo_emprestimo,
            "matricula": self.matricula,
            "codigo_livro": self.codigo_livro,
            "data_emprestimo": self.data_emprestimo.isoformat(),
            "data_devolucao": self.data_devolucao.isoformat(),
            "status": self.status
        }

    def finalizar_emprestimo(self):
        self.status = "Devolvido"

    def renovar_emprestimo(self, days=7):
        self.data_devolucao = self.data_devolucao + timedelta(days)
        return("Emprestimo renovado")