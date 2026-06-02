# Sistema Publicenter — Gerenciamento de Perfis

## Estrutura do Projeto

```
publicenter_system/
├── app.py               ← Servidor principal (inicie aqui)
├── config.py            ← Configurações do banco de dados
├── requirements.txt     ← Dependências Python
├── banco_estrutura.sql  ← Estrutura de tabelas (para referência)
├── templates/
│   └── index.html       ← Interface web
└── static/
    └── script.js        ← Lógica do frontend
```

---

## Como instalar e rodar

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configure o banco (config.py)

Abra o arquivo `config.py` e:

- Defina `DEMO_MODE = False`
- Preencha os dados de conexão:

```python
DB_CONFIG = {
    "host":     "endereco_do_servidor",
    "port":     3306,
    "user":     "seu_usuario",
    "password": "sua_senha",
    "database": "publicenter",
}
```

### 3. Inicie o sistema

```bash
python app.py
```

### 4. Acesse no navegador

```
http://localhost:5000
```

---

## Modo Demonstração

Com `DEMO_MODE = True` (padrão), o sistema funciona sem banco real,
usando dados fictícios para testes. Perfeito para demonstrar e validar.

Chamados de exemplo disponíveis:
- `2024.001.001` → Ana Paula / SEPLAN
- `2024.001.002` → Carlos Eduardo / SETIC
- `2024.001.003` → Fernanda Martins / SEMAS

---

## Adaptando ao seu banco real

Se as tabelas do publicenter têm nomes diferentes, edite as queries
dentro de `app.py` nas funções:

- `buscar_chamado()` — query de busca de chamados
- `buscar_servidor()` — query de busca de servidores
- `buscar_perfis_necessarios()` — query de regras de perfis

---

## Planilha gerada

A planilha exportada contém 3 abas:

| Aba | Conteúdo |
|-----|----------|
| 📋 Dados do Servidor | Nome, matrícula, CPF, cargo, secretaria, chamado |
| 🔑 Perfis Necessários | Lista dos sistemas e perfis com nível de acesso |
| ⚠️ Erros e Inconsistências | Problemas encontrados (e-mail inválido, situação, etc.) |
