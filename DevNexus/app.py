from datetime import datetime
from flask import Flask, render_template

# CARREGA AS FUNCIONALIDADES DO FLASK NA VARIÁVEL app.
app = Flask(__name__)

# ATUALIZAR A DATA NO RODAPÉ DAS PÁGINAS
@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}

# CARREGA A PÁGINA index.html
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html', anoAtual=2026)

@app.route('/servicos')
def servicos():
    return render_template('servicos.html', anoAtual=2026)

@app.route('/contato')
def contato():
    return render_template('contato.html', anoAtual=2026)

@app.route('/porfolio')
def portifolio():
    return render_template('portfolio.html', anoAtual=2026)

@app.route('/equipe')
def equipe():
    return render_template('equipe.html', anoAtual=2026)

# FAZ O app.py FUNCIONAR.
if __name__ == '__main__':
    app.run(debug=True)