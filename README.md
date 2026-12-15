# Sistema de Gerenciamento de Biblioteca (Python)

Sistema de gerenciamento de biblioteca via linha de comando (CLI), desenvolvido em Python com Programação Orientada a Objetos (POO) e persistência de dados em JSON com backup automático.

## Funcionalidades

- **Acervo:** Cadastro de livros com controle de estoque e disponibilidade.
- **Usuários:** Cadastro de leitores com validação de matrícula única e registro automático da data de cadastro.
- **Empréstimos e Devoluções:** Controle de empréstimos com prazo automático de 7 dias, renovação e baixa de estoque.
- **Buscas:** Pesquisa simples por título/autor ou nome de usuário, além de busca avançada combinando múltiplos critérios (título, autor e ano).
- **Relatórios:** Listagem de empréstimos ativos, relatório de empréstimos em atraso e ranking de livros mais emprestados.
- **Persistência e Backup:** Salvamento automático em arquivos `.json` (`livros.json`, `usuarios.json`, `emprestimos.json`) com cópia de segurança na pasta `backups/` antes de cada gravação.

## Arquitetura do Projeto

```text
├── models.py       # Entidades de domínio (Livro, Usuario, Emprestimo) e serialização
├── biblioteca.py   # Regras de negócio, buscas e geração de relatórios
├── storage.py      # Persistência em JSON (load/save) e rotina de backup
└── main.py         # Interface de linha de comando (CLI) e tratamento de entradas