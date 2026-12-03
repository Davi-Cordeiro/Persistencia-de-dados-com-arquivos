import sqlite3
def conectar():
    conn = sqlite3.connect('escola.db')
    return conn

def criar_tabela_estudante():   
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
            CREATE TABLE IF NOT EXISTS estudantes(
            id INTEGER PRIMARY KEY,
            nome TEXT,
            idade INTEGER,
            )
        """
    )

    conn.commit()
    conn.close()

def criar_tabela_matricula():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
            CREATE TABLE IF NOT EXISTS matricula(
            id INTEGER PRIMARY KEY,
            nome_disciplina,
            id_estudante INTEGER,
            FOREIGN KEY (estudante_id REFERECES estudantes(id))
            )
        """
    )

    conn.commit()
    conn.close()

def criar_estudante(nome, idade):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
            INSERT INTO estudantes(nome, idade) \
            VALUES(?, ?)

        """, (nome, idade)
    )

    conn.commit()
    conn.close()

def listar_estudantes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
            SELECT * FROM estudantes
        """
    )

    estudantes = cursor.fetchall()

    for estudante in estudantes:
        print(estudante)
            
    conn.commit()
    conn.close()

def criar_matricula(estudante_id, nome_disciplina):
    conn = conectar()
    cursor = conn.cursor
    cursor.execute(
        """
            INSERT INTO matricula(estudante_id, nome_disciplina)\
            VALUES(?,?)
        """, estudante_id, nome_disciplina
    )

def listar_matriculas():
    conn = conectar()
    cursor = conn.cursor
    cursor.execute(
        """
            SELECT matricula.id, estudantes.nome, matriculas.nome_disciplina 
            FROM mastricula
            JOIN estudantes ON matricula.estudante_id = estudante.id

        """
    )

    matriculas = cursor.fetchall()
    for matricula in matriculas:
        print(matricula)

    