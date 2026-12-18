
from flask import Flask, render_template, request, redirect, url_for
from database import conectar, criar_tabela

app = Flask(__name__)

def tarefas_pendentes():
    conexao = conectar()
    pendentes = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("PENDENTE",)).fetchall()
    conexao.close()

    total = len(pendentes)
    return total

def tarefas_em_andamento():
    conexao = conectar()
    processamento = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("EM_ANDAMENTO",)).fetchall()
    conexao.close()
    total = len(processamento)
    return total

def tarefas_concluidas():
    conexao = conectar()
    concluidas = conexao.execute("SELECT * FROM tarefas WHERE status=?", ("CONCLUIDA",)).fetchall()
    conexao.close()
    total = len(concluidas)
    return total

def pesquisar_titulo(titulo):
    conexao = conectar()
    pesquisa = conexao.execute("SELECT * FROM tarefas WHERE titulo LIKE ? ORDER BY data_criacao DESC",('%' + titulo + '%',)).fetchall()
    conexao.close()
    return pesquisa

@app.route("/")
def inicio():
    search = request.args.get("search", "")
   
    if search:
        tarefas = pesquisar_titulo(search)
    else:
        conexao = conectar()
        tarefas = conexao.execute("SELECT * FROM tarefas ORDER BY data_criacao DESC").fetchall()
        conexao.close()

    total_tarefas = len(tarefas)
    pendentes = tarefas_pendentes()
    em_andamento = tarefas_em_andamento()
    concluidas = tarefas_concluidas()

    return render_template(
        "index.html",
        tarefas=tarefas,
        total=total_tarefas,
        pendentes=pendentes,
        em_andamento=em_andamento,
        concluidas=concluidas,
        pesquisa=search
    )


@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    titulo = request.form["titulo"]
    descricao = request.form["descricao"]

    conexao = conectar()
    conexao.execute("INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)",(titulo, descricao))
    conexao.commit()
    conexao.close()
    return redirect(url_for("inicio"))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conexao = conectar()

    if request.method == "POST":
        titulo = request.form["titulo"]
        descricao = request.form["descricao"]
        status = request.form["status"]
        prioridade = request.form["prioridade"]

        conexao.execute("UPDATE tarefas SET titulo=?, descricao=?, status=?, prioridade=? WHERE id=?",
            (titulo, descricao, status, prioridade, id)
        )
        conexao.commit()
        conexao.close()

        return redirect(url_for("inicio"))

    tarefa = conexao.execute("SELECT * FROM tarefas WHERE id=?", (id,)).fetchone()
    conexao.close()
    return render_template("editar.html", tarefa=tarefa)

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    conexao = conectar()
    conexao.execute("DELETE FROM tarefas WHERE id=?", (id,))
    conexao.commit()
    conexao.close()
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)
