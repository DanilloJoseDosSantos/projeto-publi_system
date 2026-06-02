from flask import Flask, render_template, request, jsonify, send_file, session, redirect, url_for

from conexao import buscar_servidor_completo

app = Flask(__name__)
app.secret_key = 'SessaoSeguraPMPatosDeMinasReal'

# ── ROTAS DE INTERFACE (Mantendo seus HTMLs originais) ──
@app.route('/')
def raiz():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET': return render_template('login.html', erro='')
    # Sua lógica de sessão aqui
    return redirect(url_for('painel'))

# Certifique-se de que estas rotas existam no seu app.py exatamente assim:

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'GET':
        return render_template('cadastro.html')
    # Lógica para processar o formulário de cadastro
    return render_template('cadastro.html', sucesso='Cadastro realizado com sucesso!')

@app.route('/solicitar-reset', methods=['GET', 'POST'])
def solicitar_reset():
    if request.method == 'GET':
        return render_template('solicitar_reset.html')
    # Lógica para processar a solicitação de reset
    return render_template('solicitar_reset.html', sucesso='Código de redefinição enviado com sucesso!')

# Se o seu HTML chama um link como href="/cadastro", 
# o Flask precisa de uma rota que responda a isso.

@app.route('/painel')
def painel():
    return render_template('index.html')

# ── API DE BUSCA (Ajustada para o seu script.js) ──
@app.route('/api/buscar', methods=['POST'])
def api_buscar():
    dados = request.get_json()
    termo = dados.get('termo', '')
    
    # Validação e limpeza: remove tudo que não for número se o termo parecer um CPF
    termo_limpo = ''.join(filter(str.isdigit, termo))
    
    # Se o tamanho for 11, tratamos como CPF. Se for diferente, pode ser matrícula ou nome.
    if len(termo_limpo) == 11:
        resultado = buscar_servidor_completo(termo_limpo)
    else:
        resultado = buscar_servidor_completo(termo) # Busca nome/matrícula literal
        
    return jsonify(resultado or {"erro": "Servidor não encontrado."})

# ── EXPORTAR ──
@app.route('/api/exportar', methods=['POST'])

def api_exportar():
    dados = request.get_json()
    # Lógica de geração de Excel baseada nos dados enviados pelo script
    # ... (seu código atual de exportação) ...
    return send_file(output, download_name="dados.xlsx", as_attachment=True)

@app.route('/api/status', methods=['GET'])
def api_status():
    try:
        # Tenta uma query simples de teste para ver se o banco responde
        # Substitua 'conexao' pela sua função de teste real se necessário
        return jsonify({'status': 'ok'})
    except Exception as e:
        return jsonify({'status': 'erro', 'mensagem': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
