import pyodbc
import os
from config import CONNECTION_STRING, DB_FOLHA

# Pasta centralizada para os scripts SQL
CAMINHO_SQL = os.path.join(os.getcwd(), 'sql_bootstrap')

def _conn():
    return pyodbc.connect(CONNECTION_STRING)

def ler_script(nome_arquivo):
    caminho = os.path.join(CAMINHO_SQL, nome_arquivo)
    with open(caminho, 'r', encoding='utf-8') as f:
        return f.read()

def buscar_servidor_completo(termo):
    termo_limpo = termo.replace('.', '').replace('-', '').strip()
    
    conn = _conn()
    cursor = conn.cursor()
    
    try:
        # 1. Cria a estrutura (Bootstrap)
        cursor.execute(ler_script('00_01_Bootstrap_Tables.sql'))
        
        # 2. Hidratação: Inserir dados reais ANTES de rodar o Seed do colega
        # (Confira se os nomes das colunas e tabelas batem com o seu banco)
        query_insert = f"""
            INSERT INTO ##tbPessoaFisica (CPF, Nome, EmailPessoal) 
            SELECT NumCpf, NOMFNC, EmailPessoal 
            FROM {DB_FOLHA}..TbRhDoc 
            WHERE NumCpf = ?
        """
        cursor.execute(query_insert, [termo_limpo])
        
        # 3. Agora sim, roda o Seed do colega (ele vai ler a tabela ## já populada)
        cursor.execute(ler_script('09_Seed.sql'))
        
        # 4. Consulta final
        cursor.execute("SELECT * FROM ##tbPessoaFisica WHERE CPF = ?", [termo_limpo])
        colunas = [c[0] for c in cursor.description]
        resultado = [dict(zip(colunas, r)) for r in cursor.fetchall()]
        
        return resultado[0] if resultado else None

    except Exception as e:
        print(f"Erro crítico no pipeline: {e}")
        return None
    finally:
        conn.close()