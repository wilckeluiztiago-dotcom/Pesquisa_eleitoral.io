import sqlite3
import os
import pandas as pd

class DatabaseManager:
    def __init__(self, db_path="data/eleicoes.db", schema_path="src/schema.sql"):
        self.db_path = db_path
        self.schema_path = schema_path
        self._ensure_data_dir()
        self._init_db()

    def _ensure_data_dir(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

    def _init_db(self):
        conn = self.get_connection()
        try:
            with open(self.schema_path, 'r') as f:
                schema = f.read()
            conn.executescript(schema)
            conn.commit()
        finally:
            conn.close()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def execute_query(self, query, params=()):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            return cursor
        finally:
            conn.close()

    def fetch_dataframe(self, query, params=()):
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn, params=params)
        finally:
            conn.close()

    def insert_many(self, table, data_list):
        """
        Insere múltiplos registros em uma tabela.
        data_list: lista de dicionários onde as chaves são as colunas.
        """
        if not data_list:
            return
        
        keys = data_list[0].keys()
        columns = ', '.join(keys)
        placeholders = ', '.join(['?'] * len(keys))
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        
        values = [tuple(d[k] for k in keys) for d in data_list]
        
        conn = self.get_connection()
        try:
            conn.executemany(query, values)
            conn.commit()
        finally:
            conn.close()

if __name__ == "__main__":
    # Teste rápido
    db = DatabaseManager()
    print(f"Banco de dados inicializado em {db.db_path}")
