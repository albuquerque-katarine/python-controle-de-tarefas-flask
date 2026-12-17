# Gerenciador de Tarefas

![Gerenciador de tarefas](./assets/banner.png)

Aplicação web desenvolvida com Python, Flask e SQLite para gerenciamento de tarefas, permitindo cadastrar, visualizar, editar, acompanhar o status e excluir tarefas.

## Funcionalidades

- **Cadastrar tarefas:** adicionar título e descrição.
- **Listar tarefas:** visualizar todas as tarefas cadastradas.
- **Editar tarefas:** atualizar título, descrição, status e prioridade.
- **Excluir tarefas:** remover tarefas cadastradas.
- **Gerenciar status:** Pendente, Em andamento e Concluída.
- **Definir prioridade:** Baixa, Média e Alta.
- **Dashboard:** visualizar o total de tarefas, pendentes, em andamento e concluídas.

## Tecnologias utilizadas

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2

## Estrutura do projeto

```text
gerenciador-de-tarefas/
│
├── .venv/
│
├── assets/
│   └── banner.png
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   └── editar.html
│
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

## Instalação

**1. Clone o repositório**

```bash
git clone https://github.com/albuquerque-katarine/python-controle-de-tarefas-flask.git
```

**2. Entre na pasta do projeto**

```bash
cd gerenciador-de-tarefas
```

**3. Crie o ambiente virtual**

```bash
python -m venv .venv
```

**4. Ative o ambiente virtual**

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**5. Instale as dependências**

```bash
pip install -r requeriments.txt
```

## Executando a aplicação

Execute o seguinte comando:

```bash
python app.py
```

A aplicação estará disponível no navegador:

```text
http://127.0.0.1:5000
```

O banco de dados SQLite (`tarefas.db`) e a tabela `tarefas` são criados automaticamente quando a aplicação é executada.

## Banco de dados

O projeto utiliza SQLite para armazenar as informações das tarefas.

**Tabela: tarefas**

| Campo | Descrição |
|---|---|
| id | Identificador da tarefa |
| titulo | Título da tarefa |
| descricao | Descrição da tarefa |
| data_criacao | Data de criação |
| status | Situação da tarefa |
| prioridade | Nível de prioridade |

## Status das tarefas

- **PENDENTE:** tarefa aguardando execução.
- **EM_ANDAMENTO:** tarefa em execução.
- **CONCLUIDA:** tarefa finalizada.

## Objetivo do projeto

Projeto desenvolvido com o objetivo de praticar e consolidar conhecimentos em desenvolvimento web com Python, utilizando Flask, SQLite, operações CRUD, integração entre backend e frontend, templates Jinja2 e organização de arquivos.

## Desenvolvimento

Projeto desenvolvido para fins de estudo e portfólio, demonstrando conhecimentos básicos de desenvolvimento de aplicações web com Python e Flask.

## Contatos

E-mail: [kba.2879@gmail.com](mailto:kba.2879@gmail.com)

Linkedin: [/katarine-albuquerque](https://www.linkedin.com/in/katarine-albuquerque/)
