from models import Livro, Usuario, Emprestimo
from datetime import date

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []

    def buscar_livro_por_codigo(self,codigo_livro):
        for livro in self.livros:
            if livro.codigo_livro == codigo_livro:
                return livro

        return None

    def cadastrar_livro(self, livro):
        if self.buscar_livro_por_codigo(livro.codigo_livro):
            return False
        else:
            self.livros.append(livro)
            return True

    def buscar_usuario_por_matricula(self, matricula):
        for  usuario in self.usuarios:
            if usuario.matricula == matricula:
                return usuario
        return None

    def cadastrar_usuario(self, usuario):
        if  self.buscar_usuario_por_matricula(usuario.matricula):
            return False
        else :
            self.usuarios.append(usuario)
            return True

    def realizar_emprestimo(self, matricula, codigo_livro):
        usuario = self.buscar_usuario_por_matricula(matricula)
        livro = self.buscar_livro_por_codigo(codigo_livro)
        if not usuario or not livro :
            return False
        else:
           if not livro.emprestar_livro(1):
               return False
           codigo_emprestimo = len(self.emprestimos) + 1
           novo_emprestimo = Emprestimo(codigo_emprestimo, matricula, codigo_livro)
           self.emprestimos.append(novo_emprestimo)
           return True

    def buscar_emprestimo_por_codigo(self,  codigo_emprestimo):
        for emprestimo in self.emprestimos:
            if emprestimo.codigo_emprestimo == codigo_emprestimo:
                return emprestimo
        return None

    def realizar_devolucao(self, codigo_emprestimo):
        emprestimo = self.buscar_emprestimo_por_codigo(codigo_emprestimo)
        if not emprestimo or emprestimo.status== "Devolvido":
            return False
        livro = self.buscar_livro_por_codigo(emprestimo.codigo_livro)
        if not livro:
            return False
        livro.devolver_livro(1)
        emprestimo.finalizar_emprestimo()
        return True

    def buscar_livros(self, termo):
        resultados = []
        for livro in self.livros:
            if  termo.lower() in livro.titulo.lower() or termo.lower() in livro.autor.lower():
                resultados.append(livro)
        return resultados

    def buscar_usuarios_por_nome(self,nome):
        resultados = []
        for usuario in self.usuarios:
             if nome.lower() in usuario.nome_completo.lower():
                resultados.append(usuario)
        return resultados

    def listar_emprestimos_ativos(self):
        resultados = []
        for emprestimo in self.emprestimos:
            if emprestimo.status == "Ativo":
                resultados.append(emprestimo)
        return resultados
    
    def renovacao_emprestimo(self, codigo_emprestimo):
        emprestimo = self.buscar_emprestimo_por_codigo(codigo_emprestimo)
        if not emprestimo or emprestimo.status != "Ativo":
            return False
        else:
            emprestimo.renovar_emprestimo()
            return True

    def listar_emprestimos_em_atraso(self):
        atrasados = []
        for emprestimo in self.emprestimos:
            if emprestimo.status == "Ativo" and emprestimo.data_devolucao < date.today():
                atrasados.append(emprestimo)
        return atrasados
    
    def relatorio_livros_mais_emprestados(self):
        contagem = {}
        for emprestimo in self.emprestimos:
            cod = emprestimo.codigo_livro
            if cod in contagem:
                contagem[cod] += 1
            else:
                contagem[cod] = 1
        ranking = sorted(contagem.items(), key=lambda x: x[1], reverse=True)
        return ranking
    
    def busca_avancada_livros(self, titulo=None, autor=None, ano=None):
        resultados = [] 
        for livro in self.livros:
            if titulo and titulo.lower() not in livro.titulo.lower():
                continue
            if autor and autor.lower() not in livro.autor.lower():
                continue
            if ano and livro.ano_de_publicacao != ano:
                continue
        resultados.append(livro)
        return resultados