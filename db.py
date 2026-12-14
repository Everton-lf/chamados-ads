import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

#conectar banco de dados

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row #sqlite retorna os resultados como dicionários

    return g.db



#fechar banco de dados
def close_db(e=None):
    db = g.pop('db', None)

    if db is not None:
        db.close()

#executar as DDLs do banco de dados

@click.command('init-db')
@with_appcontext
def init_db():
    #le o conteúdo do arquivo schema.sql e executa as instruções SQL para criar as tabelas no banco de dados
    schema_path = Path(__file__).parent / 'schema.sql'

    #conecta ao banco de dados e executa o script SQL contido no arquivo schema.sql
    db = get_db()
    #executa o script SQL contido no arquivo schema.sql
    db.executescript(schema_path.read_text(encoding='utf-8'))
    db.commit()

def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db) #adiciona o comando init-db ao aplicativo Flask