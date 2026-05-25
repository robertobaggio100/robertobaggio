from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# Banco de dados simulado em memória
tarefas = [
    {"id": 1, "titulo": "Estudar para a prova de Sistemas Web", "categoria": "Estudos", "status": "Pendente"},
    {"id": 2, "titulo": "Configurar o deploy no Render", "categoria": "Trabalho", "status": "Concluído"}
]

@app.route('/')
def index():
    # Rota principal: renderiza a página e envia a lista de tarefas
    return render_template('index.html', tarefas=tarefas)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    # Rota para receber dados via POST (Integração Front-Back)
    titulo = request.form.get('titulo')
    categoria = request.form.get('categoria')
    
    if titulo and categoria:
        novo_id = len(tarefas) + 1 if tarefas else 1
        nova_tarefa = {
            "id": novo_id,
            "titulo": titulo,
            "categoria": categoria,
            "status": "Pendente"
        }
        tarefas.append(nova_tarefa)
    
    return redirect(url_for('index'))

@app.route('/alternar/<int:tarefa_id>')
def alternar(tarefa_id):
    # Rota para alterar o status da tarefa
    for tarefa in tarefas:
        if tarefa['id'] == tarea_id:
            tarefa['status'] = 'Concluído' if tarefa['status'] == 'Pendente' else 'Pendente'
            break
    return redirect(url_for('index'))

@app.route('/excluir/<int:tarefa_id>')
def excluir(tarefa_id):
    # Rota para deletar uma tarefa
    global tarefas
    tarefas = [t for t in tarefas if t['id'] != tarefa_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Configuração necessária para rodar localmente ou em servidores de deploy
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)