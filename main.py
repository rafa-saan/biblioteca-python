from biblioteca import Biblioteca
from models import Livro, Usuario
from storage import carregar_dados, salvar_dados
import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def pausar():
    input("\nPressione Enter para voltar ao menu")

def exibir_menu():
    print("=" *40)
    print("      SISTEMA DE BIBLIOTECA")
    print("=" *40)
    print("\n-- CADASTROS ---")
    print("1 - Cadastrar Livro")
    print("2 - Cadastrar Usuario")
    print("\n-- EMPRÉSTIMOS ---")
    print("3 - Realizar Empréstimo")
    print("4 - Realizar Devolução")
    print("8 - Renovar Empréstimo")
    print("7 - Listar Empréstimos Ativos")
    print("9 - Listar Empréstimos Atrasados")
    print("10 - Livros mais emprestados")
    print("\n-- PESQUISAS ---")
    print("5 - Pesquisar Livros")
    print("6 - Pesquisar Usuários")
    print("11 - Busca Avançada")
    print("\n-- SALVAR ---")
    print("0 - Salvar e Sair")
    
biblioteca = Biblioteca()
carregar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
while True:
    limpar_tela()
    exibir_menu()
    try: 
        comando = int(input("Digite uma opção: "))
        if comando == 1:
            codigo_livro = int(input("Qual o codigo do livro: "))
            titulo = input("Qual o  titulo do livro: ")
            autor = input("Qual o autor do livro: ")
            ano_de_publicacao = int(input("Qual o ano de publicação: "))
            editora = input("Qual a editora do livro: ")
            estoque = int(input("Quantos livros tem em estoque: "))
            novo_livro = Livro(codigo_livro,titulo, autor, ano_de_publicacao, editora, estoque)
            if biblioteca.cadastrar_livro(novo_livro):
                print("Livro cadastrado com sucesso!")
                salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            else:
                print("Erro: já existe um livro com esse código.")
        elif comando == 2:
            matricula = int(input("Qual a matricula: "))
            nome__completo = input("Qual seu nome completo: ")
            curso = input("Qual seu curso: ")
            telefone = input("Qual seu telefone: ")
            novo_usuario = Usuario(matricula, nome__completo, curso,telefone)
            if biblioteca.cadastrar_usuario(novo_usuario):
                print("Usuario cadastrado com sucesso!")
                salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            else :
                print("Erro: ja existe um usuario com essa matricula")
        elif comando == 3:
            matricula = int(input("Qual a  matricula: "))
            codigo_livro = int(input("Qual o codigo do livro: "))
            if biblioteca.realizar_emprestimo(matricula, codigo_livro):
                print("Emprestimo realizado")
                salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            else :
                print("Emprestimo não realizado")
            
        elif comando == 4:
            codigo_emprestimo = int(input("Qual o codigo de emprestimo: "))
            if biblioteca.realizar_devolucao(codigo_emprestimo):
                print("Devolução realizada")
                salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            else: 
                print("Devolução não realizada") 
             
        elif comando == 5:
               termo = input("Digite o termo para busca: ")
               resultados = biblioteca.buscar_livros(termo)
               if resultados:
                    for livro in resultados:
                        print(f"[{livro.codigo_livro}] {livro.titulo} - {livro.autor} | Estoque:{livro.estoque}")
               else:
                   print("Nenhum livro encontrado")
        elif comando == 6:
            nome = input("Digite o nome para busca: ")
            resultados = biblioteca.buscar_usuarios_por_nome(nome)
            if resultados:
                for usuario in resultados:
                    print(f"[{usuario.matricula}] {usuario.nome_completo} - {usuario.curso} | Telefone:{usuario.telefone}")
            else:
                print("Nenhum usuario encontrado")
        elif comando == 7:
            resultados = biblioteca.listar_emprestimos_ativos()
            if resultados:
                for emprestimo in resultados:
                    print(f"[{emprestimo.codigo_emprestimo}] {emprestimo.matricula} - {emprestimo.codigo_livro} | Data de Devolução:{emprestimo.data_devolucao.strftime('%d/%m/%Y')}")
            else:
                print("Nenhum emprestimo ativo encontrado")
        elif comando == 8:
            codigo_emprestimo = int(input("Qual o codigo de emprestimo: "))
            if biblioteca.renovacao_emprestimo(codigo_emprestimo):
                print("Renovação Realizada")
                salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            else:
                print("Renovação não Realizada")
            
        elif comando == 9:
            resultados = biblioteca.listar_emprestimos_em_atraso()
            if resultados:
                for emprestimo in resultados:
                    print(f"[{emprestimo.codigo_emprestimo}] {emprestimo.matricula} - {emprestimo.codigo_livro} | Data de Devolução:{emprestimo.data_devolucao.strftime('%d/%m/%Y')}")
            else:
                print("Nenhum emprestimo em atraso")   

        elif comando == 10:
            resultados = biblioteca.relatorio_livros_mais_emprestados()
            if resultados:
               for cod, qtd in resultados:
                    livro = biblioteca.buscar_livro_por_codigo(cod)
                    if livro:
                        print(f"[{livro.codigo_livro}] {livro.titulo} - Emprestado {qtd}x")
            else:
                print("Sem resultados")

        elif comando ==11:
            titulo = input("Titulo (ou Enter para pular): ")
            autor = input("Autor (ou Enter para pular): ")
            ano_str = input("Ano (ou Enter para pular): ")
            ano = int(ano_str) if ano_str else None
            resultados = biblioteca.busca_avancada_livros(titulo, autor, ano)
            if resultados:
                for livro in resultados:
                      print(f"[{livro.codigo_livro}] {livro.titulo} {livro.autor} | Estoque: {livro.estoque} ")  
            else:
                print("Nenhum Livro Encontrado")

        elif comando == 0:
            salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
            break
        else:
            print("Opção inválida!")
    except ValueError:
        print("Entrada inválida! Digite apenas números.")
    pausar()
input("\nPressione Enter para sair...")