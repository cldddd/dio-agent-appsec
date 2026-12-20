"""Login CORRIGIDO com consulta parametrizada. Uso em laboratório.

O banco recebe o comando e os dados separados, então o que a pessoa
digita nunca vira parte do SQL.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")
    return conn


def login(conn, usuario, senha):
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(consulta, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(conn, usuario, senha) else "Acesso negado")
