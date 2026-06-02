"""
config.py — Configurações do Sistema Governa
"""
from datetime import datetime

DEMO_MODE = False

CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=189.112.7.201,9002;"
    "DATABASE=master;"
    "UID=usr_patos;"
    "PWD=sP+5Po>t51ymr^?J;"
    "TrustServerCertificate=yes;"
)

_hoje = datetime.now()
PERIODO_REFERENCIA = _hoje.year * 100 + _hoje.month
PERIODO_FISCAL     = _hoje.year

DB_FOLHA   = "DBFLH"
DB_GOVERNA = "DBGRL"
DB_SGE     = "DBSGE"

