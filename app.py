
from flask import Flask, render_template, request, redirect, url_for
from database import criar_tabela, listar_tarefas, pesquisar_titulo, tarefas_pendentes, tarefas_em_andamento,tarefas_concluidas, cadastrar_tarefa, editar_tarefa, selecionar_por_id, remover_tarefa, filtrar_status

app = Flask(__name__)

@app.route("/")
def inicio():
    search = request.args.get("search", "")
    status = request.args.get("status", "")
   
    if search:
        tarefas = pesquisar_titulo(search)
    elif status:
        tarefas = filtrar_status(status)
    else:
        tarefas = listar_tarefas()

    total_tarefas = len(tarefas) if tarefas else 0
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
        pesquisa=search,
        filtro=status
    )


@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    titulo = request.form["titulo"]
    descricao = request.form["descricao"]
    cadastrar_tarefa(titulo, descricao)    
    return redirect(url_for("inicio"))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):    
    if request.method == "POST":
        titulo = request.form["titulo"]
        descricao = request.form["descricao"]
        status = request.form["status"]
        prioridade = request.form["prioridade"]

        editar_tarefa(titulo, descricao, status, prioridade, id)
        return redirect(url_for("inicio"))

    tarefa = selecionar_por_id(id)
    return render_template("editar.html", tarefa=tarefa)

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    remover_tarefa(id)
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)
