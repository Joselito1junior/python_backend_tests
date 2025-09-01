from flask import Flask, request, jsonify  # Importa as classes e funções necessárias do Flask

app = Flask(__name__)  # Cria uma instância do aplicativo Flask

# Exemplo de token válido para autenticação
VALID_TOKEN = "meu_token_secreto"

@app.route('/protegido')  # Define a rota '/protegido' para o endpoint protegido
def protegido():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({'erro': 'Token ausente ou inválido'}), 401
    # Extrai o token do cabeçalho (após 'Bearer ')
    token = auth_header.split(' ')[1]
    if token != VALID_TOKEN:
        return jsonify({'erro': 'Token inválido'}), 403
    return jsonify({'mensagem': 'Acesso permitido!'})

# Executa o aplicativo Flask em modo de depuração se o arquivo for executado diretamente
if __name__ == '__main__':
    app.run(debug=True)
