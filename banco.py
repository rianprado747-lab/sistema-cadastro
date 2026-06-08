import sqlite3

class ConexaoBanco: #criando uma classe para gerenciar a conexão com o banco de dados
    _instancia = None #variável de classe para armazenar a instância única da classe (para implementar o padrão singleton)
     
    def __new__(cls): #def __new__(cls):: Esse é o segredo do Singleton. Normalmente, em Python, usamos o __init__ para dar características ao objeto.
    #Mas o __new__ roda antes do __init__. Ele é o responsável por criar o objeto na memória do computador. O cls significa "a própria classe".
        if cls._instancia is None: #Verificamos se a instância já existe. Se não existir, criamos uma nova instância usando super().__new__(cls) e armazenamos na variável de classe _instancia.
            cls._instancia = super().__new__(cls)
            cls._instancia.conexao = sqlite3.connect('usuarios.db',check_same_thread = False) #Criamos a conexão com o banco de dados e armazenamos na instância. 
            #O check_same_thread=False é necessário para permitir que a conexão seja usada em diferentes threads, o que é comum em aplicações web.
            cls._instancia.cursor = cls._instancia.conexao.cursor() #Criamos um cursor para executar comandos SQL e armazenamos na instância.
            print('CONEXÃO COM O BANCO DE DADOS ESTABELECIDA') #Mensagem de confirmação de conexão estabelecida
        return cls._instancia #Retornamos a instância única da classe.
    
    def executar_comando(self, comando, parametros = ()): #O self representa o objeto que está rodando a função naquele momento. O comando vai receber o seu texto SQL (ex: "INSERT INTO...") e os parametros vão receber os dados do HTML (como o nome e o email do usuário). O Parametros=() significa que, se você não passar nenhum dado, ele começa vazio por padrão.
        self.cursor.execute(comando, parametros) #Executamos o comando SQL usando o cursor e passamos os parâmetros para evitar ataques de SQL injection.
        self.conexao.commit() #Salvamos as alterações no banco de dados.
        return self.cursor #Retornamos o cursor para que possamos usar os resultados da consulta em outras partes do código, como na hora de exibir os usuários cadastrados.
    
    def consultar_dados(self, comando, parametros = ()): #Criamos uma função para consultar dados no banco de dados. Ela recebe um comando SQL e parâmetros opcionais.
        self.cursor.execute(comando, parametros) #Executamos o comando SQL usando o cursor e passamos os parâmetros.
        return self.cursor.fetchall() #Retornamos todos os resultados da consulta usando fetchall(), que retorna uma lista de tuplas com os dados encontrados.