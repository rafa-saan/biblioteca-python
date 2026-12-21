# Sistema de Gerenciamento de Biblioteca (v3.0)

Aplicação desktop e de linha de comando desenvolvida em **Python** para gerenciamento completo de acervo, usuários, empréstimos e relatórios de uma biblioteca, utilizando **Tkinter** para a interface gráfica e **SQLite** para persistência de dados.

## Funcionalidades

- **Gestão de Livros:** Cadastro com validação de campos, controle automático de estoque, listagem em tabela e busca em tempo real por título ou autor.
- **Gestão de Usuários:** Cadastro com matrícula única, data de cadastro automática e filtro dinâmico por nome.
- **Controle de Empréstimos:** Realização de empréstimos com baixa automática no estoque, devolução e renovação diretamente pela seleção na tabela.
- **Relatórios:** Painel com empréstimos em atraso e ranking de livros mais emprestados.
- **Persistência em SQLite:** Banco de dados relacional local (`biblioteca.db`) criado automaticamente na primeira execução, com salvamento instantâneo após cada operação.
- **Duas Interfaces:** Suporte tanto à interface gráfica desktop (`gui.py`) quanto ao modo terminal (`main.py`), compartilhando a mesma lógica de negócio.

## Estrutura do Projeto

```text
biblioteca-python/
├── models.py        # Entidades do sistema (Livro, Usuario, Emprestimo)
├── biblioteca.py    # Regras de negócio, buscas e geração de relatórios
├── storage.py       # Persistência de dados em banco SQLite (sqlite3)
├── gui.py           # Interface gráfica desktop com Tkinter e ttk
├── main.py          # Interface de linha de comando (CLI)
└── .gitignore       # Arquivos ignorados pelo Git (*.db, __pycache__, etc.)
