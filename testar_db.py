import pyodbc
from config import CONNECTION_STRING

try:
    conn = pyodbc.connect(CONNECTION_STRING)
    print("Sucesso! Conexão estabelecida com o banco.")
    conn.close()
except Exception as e:
    print(f"Erro ao conectar: {e}")