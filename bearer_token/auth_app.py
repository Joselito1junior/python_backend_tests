from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

# Usuários de exemplo (em produção, use um banco de dados seguro)
USERS = {
    "usuario": "senha123"
}

# Armazena tokens gerados (em produção, use um armazenamento seguro)
TOKENS = {}

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'erro': 'Usuário e senha obrigatórios'}), 400
    if USERS.get(username) != password:
        return jsonify({'erro': 'Credenciais inválidas'}), 401
    # Gera um token aleatório
    token = secrets.token_hex(16)
    TOKENS[token] = username
    return jsonify({'token': token})

@app.route('/protegido2')
def protegido():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({'erro': 'Token ausente ou inválido'}), 401
    token = auth_header.split(' ')[1]
    if token not in TOKENS:
        return jsonify({'erro': 'Token inválido'}), 403
    return jsonify({'mensagem': f'Acesso permitido para {TOKENS[token]}!'})

if __name__ == '__main__':
    app.run(debug=True)
