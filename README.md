# Exemplos de Autenticação com Flask

Este repositório apresenta exemplos de aplicações Flask para demonstrar diferentes métodos de autenticação, incluindo uso de Bearer Token e JWT.

## Estrutura do Projeto

- `flask/app.py`: Exemplo básico de aplicação Flask.
- `bearer_token/app.py`: Autenticação simples com Bearer Token.
- `bearer_token/auth_app.py`: Autenticação com geração dinâmica de tokens.
- `bearer_token/auth_expire_app.py`: Autenticação com expiração de tokens.
- `bearer_token/jwt_app.py`: Autenticação baseada em JWT.

## Instalação

1. **Clone o repositório:**
   ```bash
   git clone <url-do-repositorio>
   cd python_backend_tests
   ```

2. **Crie um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install flask pyjwt
   ```
   - O pacote `pyjwt` é necessário para os exemplos com JWT.

## Como Executar os Exemplos

Cada exemplo pode ser executado separadamente. Por exemplo, para rodar o exemplo básico:

```bash
python flask/app.py
```

Para rodar os exemplos de autenticação:

```bash
python bearer_token/app.py
python bearer_token/auth_app.py
python bearer_token/auth_expire_app.py
python bearer_token/jwt_app.py
```

## Testando os Endpoints

Você pode testar os endpoints usando ferramentas como `curl` ou o Postman.

### Exemplo com curl

- **Exemplo básico:**
  ```bash
  curl http://127.0.0.1:5000/
  curl http://127.0.0.1:5000/meuendpoint
  ```

- **Exemplo com Bearer Token:**
  ```bash
  curl -H "Authorization: Bearer <seu_token>" http://127.0.0.1:5000/endpoint_protegido
  ```

- **Exemplo com JWT:**
  ```bash
  curl -H "Authorization: Bearer <seu_jwt>" http://127.0.0.1:5000/endpoint_jwt
  ```

Consulte o código de cada exemplo para detalhes sobre os endpoints e tokens esperados.

## Observações

- Certifique-se de que a porta 5000 está livre antes de executar os exemplos.
- Os exemplos são didáticos e não devem ser usados em produção sem adaptações de segurança.

---

Dúvidas ou sugestões? Abra uma issue ou entre em contato.
