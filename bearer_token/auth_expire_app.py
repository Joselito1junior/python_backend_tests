from flask import Flask, request, jsonify
import secrets
import time

app = Flask(__name__)

# Usuários de exemplo
USERS = {
    "usuario": "senha123"
}

# Armazena tokens e tempo de expiração
TOKENS = {}
TOKEN_EXPIRATION_SECONDS = 60  # Token expira após 60 segundos

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'erro': 'Usuário e senha obrigatórios'}), 400
    if USERS.get(username) != password:
        return jsonify({'erro': 'Credenciais inválidas'}), 401
    token = secrets.token_hex(16)
    expiration = time.time() + TOKEN_EXPIRATION_SECONDS
    TOKENS[token] = {'username': username, 'expires': expiration}
    return jsonify({'token': token, 'expira_em_segundos': TOKEN_EXPIRATION_SECONDS})

@app.route('/protegido3')
def protegido():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({'erro': 'Token ausente ou inválido'}), 401
    token = auth_header.split(' ')[1]
    token_info = TOKENS.get(token)
    if not token_info:
        return jsonify({'erro': 'Token inválido'}), 403
    if time.time() > token_info['expires']:
        return jsonify({'erro': 'Token expirado'}), 401
    return jsonify({'mensagem': f'Acesso permitido para {token_info["username"]}!'})

if __name__ == '__main__':
    app.run(debug=True)
