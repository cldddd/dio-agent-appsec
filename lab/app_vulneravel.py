"""Login VULNERÁVEL, de propósito. Uso exclusivo em laboratório.

A falha: o SQL é montado juntando o que a pessoa digitou (SQL Injection).
Este app.py é o material de estudo para pedir a análise ao DIO Agent.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")
    return conn


def login(conn, usuario, senha):
    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '" + usuario
        + "' AND senha = '" + senha + "'"
    )
    return conn.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(conn, usuario, senha) else "Acesso negado")
