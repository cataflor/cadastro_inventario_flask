import pickle
from flask import Flask, render_template, request, redirect, url_for

# Funções para manipulação dos itens e sem necessidade de input() no terminal
def criar_item():
    item = {}
    item['nome'] = request.form['nome']
    item['descricao'] = request.form['descricao']
    item['quantidade'] = int(request.form['quantidade'])
    item['valor'] = float(request.form['valor'])
    return item

def adicionar_item(itens):
    novo_item = criar_item()
    itens.append(novo_item)
    salvar_em_arquivos(itens)

def remover_item(itens, nome_item):
    for i, item in enumerate(itens):
        if item['nome'] == nome_item:
            del itens[i]
            salvar_em_arquivos(itens)
            return True
    return False

def exibir_todos_itens(itens):
    pass


def buscar_item(itens, nome_item):
    for item in itens:
        if item['nome'] == nome_item:
            return item
    return None

def salvar_em_arquivos(itens):
    with open('itens.pkl', 'wb') as arquivo:
        pickle.dump(itens, arquivo)

def recuperar_do_arquivo():
    try:
        with open('itens.pkl', 'rb') as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

# Configuração do Flask, não esquecer de instalar o Flask
app = Flask(__name__)
        
@app.route('/', methods=['GET', 'POST'])
def index():
    itens = recuperar_do_arquivo()
    
    # Adiciona novos itens caso o formulário seja submetido
    if request.method == 'POST':
        if 'acao' in request.form and request.form['acao'] == 'adicionar':
            adicionar_item(itens)
            # Volta para a página principal após adicionar
            return redirect(url_for('index')) 
    
    return render_template('index.html', itens=itens)

@app.route('/remover/<nome_item>', methods=['POST'])
def remover(nome_item):
    itens = recuperar_do_arquivo()
    remover_item(itens, nome_item)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
