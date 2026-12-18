import sqlite3

def conectar():
    conexao = sqlite3.connect("tarefas.db")
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():

    conexao = None

    try:
        conexao = conectar()

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT,
                data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'PENDENTE',
                prioridade TEXT DEFAULT 'MEDIA'
                )
            """)
        conexao.commit()
        print("Tabela criada com sucesso!")

    except sqlite3.Error as erro:        
        print(f"Erro ao criar a tabela: {erro}")
    
    finally:
        if conexao:
            conexao.close()

def pesquisar_titulo(search):

    conexao = None
    pesquisa = None
    
    try:
        conexao = conectar()
        pesquisa = conexao.execute("SELECT * FROM tarefas WHERE titulo LIKE ? ORDER BY data_criacao DESC",('%' + search + '%',)).fetchall()
    
    except sqlite3.Error as erro:
        print(f"Erro ao pesquisar título: {erro}")
    finally:
        if conexao:
            conexao.close()
    return pesquisa

def listar_tarefas():
    conexao = None
    tarefas = None

    try:
        conexao = conectar()
        tarefas = conexao.execute("SELECT * FROM tarefas ORDER BY data_criacao DESC").fetchall()
    
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefas: {erro}")
    finally:
        if conexao:    
            conexao.close()
    return tarefas

def tarefas_pendentes():
    conexao = None
    total = 0

    try:
        conexao = conectar()
        pendentes = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("PENDENTE",)).fetchall()
        total = len(pendentes)
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefas pendentes: {erro}")    
    finally:
        if conexao:    
            conexao.close()
    return total

def tarefas_em_andamento():
    conexao = None
    total = 0
    try:
        conexao = conectar()
        em_andamento = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("EM_ANDAMENTO",)).fetchall()
        total = len(em_andamento)
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefas em andamento: {erro}")
    finally:
        if conexao:    
            conexao.close()
    return total

def tarefas_concluidas():
    conexao = None
    total = 0
    try:
        conexao = conectar()
        concluidas = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("CONCLUIDA",)).fetchall()
        total = len(concluidas)
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefas em concluídas: {erro}")
    finally:
        if conexao:    
            conexao.close()
    return total

def cadastrar_tarefa(titulo, descricao):
    conexao = None
    try:
        conexao = conectar()
        conexao.execute("INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)",(titulo, descricao))
        conexao.commit()
    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar tarefa: {erro}")
    finally:
        if conexao:
            conexao.close()

def editar_tarefa(titulo, descricao, status, prioridade, id):
    conexao = None
    try:
        conexao = conectar()
        conexao.execute("UPDATE tarefas SET titulo=?, descricao=?, status=?, prioridade=? WHERE id=?",
           (titulo, descricao, status, prioridade, id)
        )
        conexao.commit()
    except sqlite3.Error as erro:
        print(f"Erro ao atualizar tarefa: {erro}")
    finally:
        if conexao:
            conexao.close()

def selecionar_por_id(id):
    conexao = None
    try:
        conexao = conectar()
        tarefa = conexao.execute("SELECT * FROM tarefas WHERE id=?", (id,)).fetchone()
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefa por Id: {erro}")
    finally:
        if conexao:
            conexao.close()
    return tarefa

def remover_tarefa(id):
    conexao = None
    try:
        conexao = conectar()
        conexao.execute("DELETE FROM tarefas WHERE id=?", (id,))
        conexao.commit()
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefa por Id: {erro}")
    finally:
        if conexao:
            conexao.close()

def filtrar_status(status):
    conexao = None
    tarefa = None
    try:
        conexao = conectar()
        tarefa = conexao.execute("SELECT * FROM tarefas WHERE status=? ORDER BY data_criacao DESC", (status,)).fetchall()
    except sqlite3.Error as erro:
        print(f"Erro ao selecionar tarefa por status: {erro}")
    finally:
        if conexao:
            conexao.close()
    return tarefa