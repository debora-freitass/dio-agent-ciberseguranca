"""Demonstração didática de consulta SQLite em laboratório local.

O banco é temporário, criado em memória e contém somente dados fictícios.
Todas as entradas são enviadas como parâmetros SQL. Não use esta demonstração
em produção nem a exponha em rede.
"""

import sqlite3


def criar_banco_de_laboratorio() -> sqlite3.Connection:
    """Cria um banco efêmero com registros inteiramente fictícios."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (usuario TEXT NOT NULL, nome TEXT NOT NULL)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (usuario, nome) VALUES (?, ?)",
        [
            ("ana", "Ana Exemplo"),
            ("bruno", "Bruno Exemplo"),
            ("carla", "Carla Exemplo"),
        ],
    )
    return conexao


def buscar_usuario(
    conexao: sqlite3.Connection, entrada: str
) -> list[tuple[str, str]]:
    """Busca um usuário tratando a entrada como dado, não como SQL."""
    consulta = "SELECT usuario, nome FROM usuarios WHERE usuario = ?"
    return conexao.execute(consulta, (entrada,)).fetchall()


def main() -> None:
    print("Consulta de usuários fictícios — SQLite local em memória")
    entrada = input("Nome de usuário para pesquisar: ").strip()
    conexao = criar_banco_de_laboratorio()
    try:
        resultados = buscar_usuario(conexao, entrada)
        if resultados:
            print("Resultados:")
            for usuario, nome in resultados:
                print(f"- {usuario}: {nome}")
        else:
            print("Nenhum registro encontrado.")
    except sqlite3.Error as erro:
        print(f"Erro SQL no laboratório: {erro}")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
