import tkinter as tk
from tkinter import ttk, messagebox
from  biblioteca import Biblioteca
from storage import carregar_dados, salvar_dados
from models import Livro, Usuario

biblioteca = Biblioteca()
carregar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)


def cadastrar_livro_gui():
    #1. Pega os textos já removendo espaços extras
    
    titulo = entry_titulo.get().strip()
    autor = entry_autor.get().strip()
    editora = entry_editora.get().strip()
    
    #2. Valida se  algum campo  obrigatório ficou vazio
    if not titulo or not autor or not editora:
        messagebox.showwarning("Campos vazios", "Preencha Título, Autor e Editora antes de cadastrar.")
        return # Interrompe a função aqui e não cadastra nada
    
    #3. Só  depois disso faz a conversão dos números e o cadastro
    try:
        codigo = int(entry_codigo.get().strip())
        ano = int(entry_ano.get().strip())
        estoque = int(entry_estoque.get().strip())
    except ValueError:
        messagebox.showerror("Erro", "Código, Ano e Estoque devem ser números inteiros.")
        return

    novo_livro = Livro(codigo, titulo, autor, ano, editora, estoque)
    if biblioteca.cadastrar_livro(novo_livro):
        salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
        atualizar_tabela_livros()
        messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
        entry_titulo.delete(0, tk.END)
        entry_autor.delete(0, tk.END)
        entry_editora.delete(0, tk.END)
        entry_codigo.delete(0, tk.END)
        entry_ano.delete(0, tk.END)
        entry_estoque.delete(0, tk.END)
        entry_codigo.focus()
    else:
        messagebox.showerror("Erro", "Já existe um livro com esse código.")

def atualizar_tabela_livros(lista=None):
    for item in tabela_livros.get_children():
        tabela_livros.delete(item)

    # Se nenhuma lista for passada, mostra todos os livros
    livros_exibir = biblioteca.livros if lista is None else lista

    for livro in livros_exibir:
        tabela_livros.insert("", tk.END, values=(
            livro.codigo_livro,
            livro.titulo,
            livro.autor,
            livro.ano_de_publicacao,
            livro.editora,
            livro.estoque
        ))


def filtrar_livros(event=None):
    termo = entry_busca_livro.get().strip()
    if termo:
        resultados = biblioteca.buscar_livros(termo)
        atualizar_tabela_livros(resultados)
    else:
        atualizar_tabela_livros()  # Campo vazio volta a mostrar tudo

#1 Criação da Janela
janela = tk.Tk()
janela.title("Sistema de Biblioteca")
janela.geometry("850x680")

#2 Criação dos container com Notebook
notebook = ttk.Notebook(janela)
notebook.pack(fill="both", expand=True,  padx=10, pady=10)

#3 Criação dos Frames como abas no Notebook 
aba_livros = ttk.Frame(notebook, padding=15)
aba_usuarios = ttk.Frame(notebook, padding=15)
aba_emprestimos = ttk.Frame(notebook, padding=15)
aba_relatorios = ttk.Frame(notebook, padding=15)

#4 Adiciona os Frames como Abas
notebook.add(aba_livros, text="Livros")
notebook.add(aba_usuarios, text="Usuários")
notebook.add(aba_emprestimos, text="Empréstimos")
notebook.add(aba_relatorios, text="Relatórios")

#==========================================
# CONTEÚDO DA ABA 1: Livros (usando grid)
# ==========================================

frame_livros = ttk.LabelFrame(aba_livros, text="Cadastrar  Novo Livro", padding=10)
frame_livros.pack(fill="x", padx=10, pady=10)
frame_livros.columnconfigure(1, weight=1)

ttk.Label(frame_livros, text="Código:",).grid(row=0, column=0, sticky="w", pady=5)
entry_codigo = ttk.Entry(frame_livros)
entry_codigo.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_livros, text="Título:").grid(row=1, column=0, sticky="w",  pady=5)
entry_titulo = ttk.Entry(frame_livros)
entry_titulo.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_livros, text="Autor:").grid(row=2, column=0, sticky="w", pady=5)
entry_autor = ttk.Entry(frame_livros)
entry_autor.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_livros, text="Ano:").grid(row=3, column=0, sticky="w", pady=5)
entry_ano = ttk.Entry(frame_livros)
entry_ano.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_livros, text="Editora:").grid(row=4, column=0, sticky="w", pady=5)
entry_editora = ttk.Entry(frame_livros)
entry_editora.grid(row=4, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_livros, text="Estoque:").grid(row=5, column=0, sticky="w", pady=5)
entry_estoque = ttk.Entry(frame_livros)
entry_estoque.grid(row=5, column=1, sticky="ew", padx=5, pady=5)

ttk.Button(frame_livros, text="Cadastrar Livro", command=cadastrar_livro_gui).grid(row=6, column=0, columnspan=2, pady=15)

frame_busca_livro = ttk.Frame(aba_livros)
frame_busca_livro.pack(fill="x", padx=10, pady=(0, 5))

# Container da tabela (estica para ocupar o resto da tela)
frame_tabela = ttk.LabelFrame(aba_livros, text="Acervo Cadastrado", padding=10)
frame_tabela.pack(fill="both", expand=True, padx=10, pady=10)

# Define os nomes internos das colunas
colunas = ("codigo", "titulo", "autor", "ano", "editora", "estoque")

# show="headings" esconde a coluna vazia padrão da esquerda
tabela_livros = ttk.Treeview(frame_tabela, columns=colunas, show="headings")

# Configura o texto do cabeçalho de cada coluna
tabela_livros.heading("codigo", text="Código")
tabela_livros.heading("titulo", text="Título")
tabela_livros.heading("autor", text="Autor")
tabela_livros.heading("ano", text="Ano")
tabela_livros.heading("editora", text="Editora")
tabela_livros.heading("estoque", text="Estoque")

# Configura largura e alinhamento (anchor="center" centraliza números)
tabela_livros.column("codigo", width=70, anchor="center")
tabela_livros.column("titulo", width=200)
tabela_livros.column("autor", width=150)
tabela_livros.column("ano", width=60, anchor="center")
tabela_livros.column("editora", width=130)
tabela_livros.column("estoque", width=70, anchor="center")

# Barra de rolagem vertical ligada à tabela
scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela_livros.yview)
tabela_livros.configure(yscrollcommand=scrollbar.set)

# Posiciona tabela à esquerda e scrollbar à direita
tabela_livros.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")
atualizar_tabela_livros()

# Barra de busca de Livros


ttk.Label(frame_busca_livro, text="Buscar (Título ou Autor):").pack(side="left", padx=(0, 5))
entry_busca_livro = ttk.Entry(frame_busca_livro)
entry_busca_livro.pack(side="left", fill="x", expand=True)

# Dispara a busca a cada tecla solta
entry_busca_livro.bind("<KeyRelease>", filtrar_livros)

def cadastrar_usuario_gui():
    nome = entry_nome.get().strip()
    curso = entry_curso.get().strip()
    telefone = entry_telefone.get().strip()

    if not nome or not curso or not telefone:
        messagebox.showwarning("Campos vazios", "Preencha Nome, Curso e Telefone antes de cadastrar.")
        return

    try:
        matricula = int(entry_matricula.get().strip())
    except ValueError:
        messagebox.showerror("Erro", "A matrícula deve ser um número inteiro.")
        return

    novo_usuario = Usuario(matricula, nome, curso, telefone)
    if biblioteca.cadastrar_usuario(novo_usuario):
        salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
        atualizar_tabela_usuarios()
        messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
        entry_matricula.delete(0, tk.END)
        entry_nome.delete(0, tk.END)
        entry_curso.delete(0, tk.END)
        entry_telefone.delete(0, tk.END)
        entry_matricula.focus()
    else:
        messagebox.showerror("Erro", "Já existe um usuário com essa matrícula.")


def atualizar_tabela_usuarios(lista=None):
    for item in tabela_usuarios.get_children():
        tabela_usuarios.delete(item)

    usuarios_exibir = biblioteca.usuarios if lista is None else lista

    for usuario in usuarios_exibir:
        tabela_usuarios.insert("", tk.END, values=(
            usuario.matricula,
            usuario.nome_completo,
            usuario.curso,
            usuario.telefone,
            usuario.data_cadastro.strftime("%d/%m/%Y")
        ))


def filtrar_usuarios(event=None):
    termo = entry_busca_usuario.get().strip()
    if termo:
        resultados = biblioteca.buscar_usuarios_por_nome(termo)
        atualizar_tabela_usuarios(resultados)
    else:
        atualizar_tabela_usuarios()

# ==========================================
# CONTEÚDO DA ABA 2: Usuários
# ==========================================
frame_usuarios = ttk.LabelFrame(aba_usuarios, text="Cadastrar Novo Usuário", padding=10)
frame_usuarios.pack(fill="x", padx=10, pady=10)
frame_usuarios.columnconfigure(1, weight=1)

ttk.Label(frame_usuarios, text="Matrícula:").grid(row=0, column=0, sticky="w", pady=5)
entry_matricula = ttk.Entry(frame_usuarios)
entry_matricula.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_usuarios, text="Nome Completo:").grid(row=1, column=0, sticky="w", pady=5)
entry_nome = ttk.Entry(frame_usuarios)
entry_nome.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_usuarios, text="Curso:").grid(row=2, column=0, sticky="w", pady=5)
entry_curso = ttk.Entry(frame_usuarios)
entry_curso.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_usuarios, text="Telefone:").grid(row=3, column=0, sticky="w", pady=5)
entry_telefone = ttk.Entry(frame_usuarios)
entry_telefone.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

ttk.Button(frame_usuarios, text="Cadastrar Usuário", command=cadastrar_usuario_gui).grid(
    row=4, column=0, columnspan=2, pady=10
)
# Barra de busca de Usuários
frame_busca_usuario = ttk.Frame(aba_usuarios)
frame_busca_usuario.pack(fill="x", padx=10, pady=(0, 5))

# Tabela de Usuários
frame_tabela_usuarios = ttk.LabelFrame(aba_usuarios, text="Usuários Cadastrados", padding=10)
frame_tabela_usuarios.pack(fill="both", expand=True, padx=10, pady=10)

colunas_usuarios = ("matricula", "nome", "curso", "telefone", "data_cadastro")
tabela_usuarios = ttk.Treeview(frame_tabela_usuarios, columns=colunas_usuarios, show="headings")

tabela_usuarios.heading("matricula", text="Matrícula")
tabela_usuarios.heading("nome", text="Nome Completo")
tabela_usuarios.heading("curso", text="Curso")
tabela_usuarios.heading("telefone", text="Telefone")
tabela_usuarios.heading("data_cadastro", text="Cadastro")

tabela_usuarios.column("matricula", width=80, anchor="center")
tabela_usuarios.column("nome", width=220)
tabela_usuarios.column("curso", width=160)
tabela_usuarios.column("telefone", width=120, anchor="center")
tabela_usuarios.column("data_cadastro", width=90, anchor="center")

scroll_usuarios = ttk.Scrollbar(frame_tabela_usuarios, orient="vertical", command=tabela_usuarios.yview)
tabela_usuarios.configure(yscrollcommand=scroll_usuarios.set)

tabela_usuarios.pack(side="left", fill="both", expand=True)
scroll_usuarios.pack(side="right", fill="y")

# Carrega os usuários salvos no JSON ao abrir o programa
atualizar_tabela_usuarios()



ttk.Label(frame_busca_usuario, text="Buscar por Nome:").pack(side="left", padx=(0, 5))
entry_busca_usuario = ttk.Entry(frame_busca_usuario)
entry_busca_usuario.pack(side="left", fill="x", expand=True)

# Dispara a busca a cada tecla solta
entry_busca_usuario.bind("<KeyRelease>", filtrar_usuarios)

def realizar_emprestimo_gui():
    try:
        matricula = int(entry_emp_matricula.get().strip())
        codigo_livro = int(entry_emp_livro.get().strip())
    except ValueError:
        messagebox.showerror("Erro", "Matrícula e Código do Livro devem ser números inteiros.")
        return

    if biblioteca.realizar_emprestimo(matricula, codigo_livro):
        salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
        atualizar_tabela_emprestimos()
        atualizar_tabela_livros()  # Atualiza o estoque na aba Livros
        messagebox.showinfo("Sucesso", "Empréstimo realizado com sucesso!")
        entry_emp_matricula.delete(0, tk.END)
        entry_emp_livro.delete(0, tk.END)
        entry_emp_matricula.focus()
        atualizar_relatorios()
    else:
        messagebox.showerror("Erro", "Não foi possível realizar o empréstimo.\nVerifique matrícula, código do livro ou estoque.")


def atualizar_tabela_emprestimos():
    for item in tabela_emprestimos.get_children():
        tabela_emprestimos.delete(item)

    for emp in biblioteca.listar_emprestimos_ativos():
        tabela_emprestimos.insert("", tk.END, values=(
            emp.codigo_emprestimo,
            emp.matricula,
            emp.codigo_livro,
            emp.data_devolucao.strftime("%d/%m/%Y"),
            emp.status
        ))


def realizar_devolucao_gui():
    selecionado = tabela_emprestimos.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um empréstimo na tabela para devolver.")
        return

    # Pega os valores da linha clicada; o índice [0] é o código do empréstimo
    valores = tabela_emprestimos.item(selecionado[0], "values")
    codigo_emprestimo = int(valores[0])

    if biblioteca.realizar_devolucao(codigo_emprestimo):
        salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
        atualizar_tabela_emprestimos()
        atualizar_tabela_livros()  # Devolve 1 unidade ao estoque na aba Livros
        messagebox.showinfo("Sucesso", f"Empréstimo #{codigo_emprestimo} devolvido com sucesso!")
        atualizar_relatorios()
    else:
        messagebox.showerror("Erro", "Não foi possível realizar a devolução.")


def renovar_emprestimo_gui():
    selecionado = tabela_emprestimos.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um empréstimo na tabela para renovar.")
        return

    valores = tabela_emprestimos.item(selecionado[0], "values")
    codigo_emprestimo = int(valores[0])

    if biblioteca.renovacao_emprestimo(codigo_emprestimo):
        salvar_dados(biblioteca.livros, biblioteca.usuarios, biblioteca.emprestimos)
        atualizar_tabela_emprestimos()
        messagebox.showinfo("Sucesso", f"Empréstimo #{codigo_emprestimo} renovado com sucesso!")
        atualizar_relatorios()
    else:
        messagebox.showerror("Erro", "Não foi possível renovar o empréstimo.")

# ==========================================
# CONTEÚDO DA ABA 3: Empréstimos
# ==========================================
frame_emp_form = ttk.LabelFrame(aba_emprestimos, text="Novo Empréstimo", padding=10)
frame_emp_form.pack(fill="x", padx=10, pady=10)
frame_emp_form.columnconfigure(1, weight=1)

ttk.Label(frame_emp_form, text="Matrícula do Usuário:").grid(row=0, column=0, sticky="w", pady=5)
entry_emp_matricula = ttk.Entry(frame_emp_form)
entry_emp_matricula.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(frame_emp_form, text="Código do Livro:").grid(row=1, column=0, sticky="w", pady=5)
entry_emp_livro = ttk.Entry(frame_emp_form)
entry_emp_livro.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

ttk.Button(frame_emp_form, text="Realizar Empréstimo", command=realizar_emprestimo_gui).grid(
    row=2, column=0, columnspan=2, pady=10
)

# Barra de botões de ação para o empréstimo selecionado
frame_emp_acoes = ttk.Frame(aba_emprestimos)
frame_emp_acoes.pack(fill="x", padx=10, pady=(0, 5))

ttk.Button(frame_emp_acoes, text="Devolver Selecionado", command=realizar_devolucao_gui).pack(side="left", padx=5)
ttk.Button(frame_emp_acoes, text="Renovar Selecionado", command=renovar_emprestimo_gui).pack(side="left", padx=5)

# Tabela de Empréstimos Ativos
frame_tabela_emp = ttk.LabelFrame(aba_emprestimos, text="Empréstimos Ativos", padding=10)
frame_tabela_emp.pack(fill="both", expand=True, padx=10, pady=5)

colunas_emp = ("codigo", "matricula", "livro", "devolucao", "status")
tabela_emprestimos = ttk.Treeview(frame_tabela_emp, columns=colunas_emp, show="headings")

tabela_emprestimos.heading("codigo", text="Cód. Empréstimo")
tabela_emprestimos.heading("matricula", text="Matrícula")
tabela_emprestimos.heading("livro", text="Cód. Livro")
tabela_emprestimos.heading("devolucao", text="Data Devolução")
tabela_emprestimos.heading("status", text="Status")

tabela_emprestimos.column("codigo", width=110, anchor="center")
tabela_emprestimos.column("matricula", width=100, anchor="center")
tabela_emprestimos.column("livro", width=100, anchor="center")
tabela_emprestimos.column("devolucao", width=120, anchor="center")
tabela_emprestimos.column("status", width=100, anchor="center")

scroll_emp = ttk.Scrollbar(frame_tabela_emp, orient="vertical", command=tabela_emprestimos.yview)
tabela_emprestimos.configure(yscrollcommand=scroll_emp.set)

tabela_emprestimos.pack(side="left", fill="both", expand=True)
scroll_emp.pack(side="right", fill="y")

# Carrega os empréstimos ativos ao abrir o programa
atualizar_tabela_emprestimos()

def atualizar_relatorios():
    # 1. Atualiza tabela de Empréstimos em Atraso
    for item in tabela_atrasos.get_children():
        tabela_atrasos.delete(item)

    for emp in biblioteca.listar_emprestimos_em_atraso():
        tabela_atrasos.insert("", tk.END, values=(
            emp.codigo_emprestimo,
            emp.matricula,
            emp.codigo_livro,
            emp.data_devolucao.strftime("%d/%m/%Y")
        ))

    # 2. Atualiza tabela de Livros Mais Emprestados
    for item in tabela_ranking.get_children():
        tabela_ranking.delete(item)

    ranking = biblioteca.relatorio_livros_mais_emprestados()
    for posicao, (cod, qtd) in enumerate(ranking, start=1):
        livro = biblioteca.buscar_livro_por_codigo(cod)
        titulo = livro.titulo if livro else "Livro não encontrado"
        tabela_ranking.insert("", tk.END, values=(
            f"{posicao}º",
            cod,
            titulo,
            f"{qtd}x"
        ))

# ==========================================
# CONTEÚDO DA ABA 4: Relatórios
# ==========================================
ttk.Button(aba_relatorios, text="Atualizar Relatórios", command=atualizar_relatorios).pack(
    anchor="w", padx=10, pady=(0, 10)
)

# --- Tabela 1: Empréstimos em Atraso ---
frame_atrasos = ttk.LabelFrame(aba_relatorios, text="Empréstimos em Atraso", padding=10)
frame_atrasos.pack(fill="both", expand=True, padx=10, pady=5)

colunas_atrasos = ("codigo", "matricula", "livro", "devolucao")
tabela_atrasos = ttk.Treeview(frame_atrasos, columns=colunas_atrasos, show="headings", height=6)

tabela_atrasos.heading("codigo", text="Cód. Empréstimo")
tabela_atrasos.heading("matricula", text="Matrícula")
tabela_atrasos.heading("livro", text="Cód. Livro")
tabela_atrasos.heading("devolucao", text="Vencimento")

tabela_atrasos.column("codigo", width=120, anchor="center")
tabela_atrasos.column("matricula", width=110, anchor="center")
tabela_atrasos.column("livro", width=110, anchor="center")
tabela_atrasos.column("devolucao", width=120, anchor="center")

scroll_atrasos = ttk.Scrollbar(frame_atrasos, orient="vertical", command=tabela_atrasos.yview)
tabela_atrasos.configure(yscrollcommand=scroll_atrasos.set)

tabela_atrasos.pack(side="left", fill="both", expand=True)
scroll_atrasos.pack(side="right", fill="y")

# --- Tabela 2: Livros Mais Emprestados ---
frame_ranking = ttk.LabelFrame(aba_relatorios, text="Livros Mais Emprestados", padding=10)
frame_ranking.pack(fill="both", expand=True, padx=10, pady=5)

colunas_ranking = ("posicao", "codigo", "titulo", "quantidade")
tabela_ranking = ttk.Treeview(frame_ranking, columns=colunas_ranking, show="headings", height=6)

tabela_ranking.heading("posicao", text="Posição")
tabela_ranking.heading("codigo", text="Cód. Livro")
tabela_ranking.heading("titulo", text="Título")
tabela_ranking.heading("quantidade", text="Empréstimos")

tabela_ranking.column("posicao", width=80, anchor="center")
tabela_ranking.column("codigo", width=100, anchor="center")
tabela_ranking.column("titulo", width=300)
tabela_ranking.column("quantidade", width=110, anchor="center")

scroll_ranking = ttk.Scrollbar(frame_ranking, orient="vertical", command=tabela_ranking.yview)
tabela_ranking.configure(yscrollcommand=scroll_ranking.set)

tabela_ranking.pack(side="left", fill="both", expand=True)
scroll_ranking.pack(side="right", fill="y")

# Carrega os relatórios ao abrir o programa
atualizar_relatorios()

janela.mainloop()