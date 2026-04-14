from flask import Flask, render_template, request 
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)

# pag inicial (login)
@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'GET':
        return render_template('login.html')

    # pegando os dados do formulario
    username = request.form['user']
    password = request.form['pass']

    #validando os campos de dados
    if not username or not password:
        return 'Preencha todos os Dados'
    # conexao com banco de dados para verificar o usuario
    try:
        with sqlite3.connect('instance/users.db') as conn:
            cursor = conn.cursor()

            cursor.execute('SELECT password FROM users WHERE name = ?', (username,))
            user = cursor.fetchone()
    
    except Exception:
        return 'Erro interno, tente novamente'
    # usuario nao encontrado
    if user is None:
        return 'Usuario ou senha invalidos'
    
    # verifica a senha
    if not check_password_hash(user[0], password):
        return 'Usuario ou senha invalidos'

    return 'Login bem-sucedido!'

# pag de criar usuario
@app.route('/create_account', methods=['POST', 'GET'])
def create_account_():
    
    if request.method == 'GET':
        return render_template('create_account.html')
    
    username = request.form['user']
    mail = request.form['mail']
    age = request.form['age']
    
    # cria hash de senha com salting para segurança
    password = generate_password_hash(request.form['pass'])

    # Valida todos os dados
    if not username or not mail or not age or not password:
        return 'Preencha todos os Dados'

    try:   # conexao com banco de dados 
        with sqlite3.connect('instance/users.db') as conn:
            cursor = conn.cursor()

            # inserindo os dados do usuario no banco de dados
            cursor.execute('''
                INSERT INTO users (name, mail, age, password)
                VALUES (?, ?, ?, ?)
            ''', (username, mail, age, password))

            conn.commit()

    except sqlite3.IntegrityError:
        return 'Não foi possível criar a conta'

    except Exception:
        return 'Erro interno, tente novamente'

    return 'Conta criada com sucesso!'


if __name__ == '__main__':
    app.run(debug=True)