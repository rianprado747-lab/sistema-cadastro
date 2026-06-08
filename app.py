from banco import ConexaoBanco
# importamos a classe ConexaoBanco do arquivo banco.py para usar a conexão com o banco de dados em nossa aplicação Flask.

#1. Importando as bibliotecas necessárias do Flask
from flask import Flask, render_template, request, redirect,  url_for 
''' flask é um tradutor de Python para a web, ou seja, ele permite criar aplicações web usando Python. 
render_template é uma função do Flask que permite renderizar arquivos HTML.'''

import sqlite3 #importamos a ferramenta de banco de dados do nativa  do python 

import  os # ajuda python a ler pastas do windows

#2. Iniciando a aplicação Flask

app = Flask(__name__)#dizemos para o python criar uma aplicação web chamada app, usando a classe Flask.
#O __name__ é uma variável especial do Python que representa o nome do módulo atual. Ele é usado para ajudar 
# o Flask a localizar os arquivos de template e outros recursos relacionados à aplicação.

#Criando o banco de dados 

def init_db():
    #pega o caminho exato onde o arquivo app.py esta salvo
    pasta_atual = os.path.dirname(os.path.abspath(__file__))

    # Junta o caminho da pasta com o nome do arquivo do banco

    caminho_banco = os.path.join(pasta_atual, 'usuarios.db')

# abre a conexão. Se o arquivo ' usuarios db'  não existir, o python cria na hora.  
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()#o cursor é como se fosser nosso assistente. É ele quem "digita " os comandos lá dentro 

# aqui damos a ordem para criar a nossa pranilha(tabela) chamada 'usuarios' 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        senha TEXT NOT NULL
    )
''')

#  Salvamos (commit) as alteracoes e mandamos o assistente fechar  a porta(close)
    conexao.commit()
    conexao.close()

# rodamos  a função para garantir que a tabela seja criada logo que o sistema ligar
init_db()

#3. Criando a rota para a página inicial

@app.route('/')#chamamos de rota a URL que os usuários vão acessar para chegar a uma página específica da aplicação.

def index():#estamos dizendo que quando um usuário acessar a rota '/', a função index() será executada.

    #O python vai procurar e carregar o arquivo index.html dentro da pasta templates
    return render_template('index.html')

#Rota do cadastro, quando o botao do formulario é clicado  os dados vem pra cá 
@app.route('/cadastrar', methods=['POST'])
def cadastrar_usuario():
    #Puxamos os dados pelo nome de cada input do html
    nome_digitado = request.form['nome']
    email_digitado = request.form['email']
    senha_digitada = request.form['senha']

    db = ConexaoBanco() #Criamos uma instância da classe ConexaoBanco para usar a conexão com o banco de dados.

    comando_sql = 'INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)' #Criamos o comando SQL para inserir os dados na tabela de usuários. Usamos os pontos de interrogação como placeholders para os valores que serão inseridos.

    db.executar_comando(comando_sql, (nome_digitado, email_digitado, senha_digitada)) #Executamos o comando SQL usando a função executar_comando da classe ConexaoBanco, passando o comando e os valores dos parâmetros.

    return "USUARIO CADASTRADO COM SUCESSO!" #Retornamos uma mensagem de sucesso para o usuário.

    #Abrimos o banco novamente usuando caminho seguro
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_banco = os.path.join(pasta_atual, 'usuarios.db')

    conexao = sqlite3 .connect(caminho_banco)
    cursor =  conexao.cursor()

    #inserimos os dados usando os pontos de interrogação como proteção (evita invasões)
    cursor.execute('INSERT INTO usuarios (nome, email, senha) VALUES (?,  ?,  ?)',  (nome_digitado, email_digitado, senha_digitada))

    conexao.commit()
    conexao .close()

    #depois de salvar, mandamos o usuario de volta para a tela inical
    
    return  redirect(url_for('index'))

@app.route('/usuarios') #Criamos uma rota para exibir os usuários cadastrados. Quando um usuário acessar a rota '/usuarios', a função exibir_usuarios() será executada.
def exibir_usuarios():
    db = ConexaoBanco() #Criamos uma instância da classe ConexaoBanco para usar a conexão com o banco de dados.

    comando_sql = 'SELECT nome, email FROM usuarios' #Criamos o comando SQL para selecionar os nomes e emails dos usuários cadastrados.
    lista_usuarios = db.consultar_dados(comando_sql) #Executamos o comando SQL usando a função consultar_dados da classe ConexaoBanco e armazenamos os resultados em uma variável.

    return render_template('usuarios.html', usuarios = lista_usuarios) #Renderizamos o arquivo usuarios.html e passamos a lista de usuários como uma variável para ser usada no template.

#4. Ligando o servidor para rodar a aplicação
if __name__ == '__main__':
    app.run(debug=True) 
    #O debug=True é usado para facilitar o desenvolvimento, ele permite que o servidor seja reiniciado automaticamente quando houver mudanças no código e também exibe mensagens de erro detalhadas no navegador.
    
 # para testar a aplicação, basta rodar o comando "python app.py" no terminal, e acessar o link http que aparecerá no terminal (geralmente http://