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
        conexao.close()

