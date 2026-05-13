```
  # API com Redis + FastAPI + Worker Assíncrono

  Projeto desenvolvido com **FastAPI**, **Redis** e **Docker**, simulando um sistema de processamento assíncrono com:

  - **Cache inteligente**
  - **Fila de pedidos**
  - **Controle de requisições por IP**
  - **Worker consumidor**
  - **Containers independentes**

  ---

  # Tecnologias Utilizadas

  - Python 3
  - FastAPI
  - Redis
  - Docker
  - Docker Compose
  - Uvicorn

  ---

  # Estrutura do Projeto

  ```bash
  Meu_projeto_Redis/
  │
  ├── api/
  │   ├── main.py
  │   ├── Dockerfile
  │   └── requirements.txt
  │
  ├── worker/
  │   ├── worker.py
  │   ├── Dockerfile
  │   └── requirements.txt
  │
  ├── docker-compose.yml
  └── README.md
  ```

  ---

  # Funcionalidades

  ## 1. Cache Inteligente

  Endpoint:

  ```http
  GET /cache
  ```

  Funcionamento:

  - Primeira requisição → gera dados novos (**MISS**)
  - Próximas requisições em até 30 segundos → retorna cache (**HIT**)

  Exemplo de resposta:

  ```json
  {
    "mensagem": "Dados novos do servidor",
    "timestamp": "2026-05-13T10:00:00"
  }
  ```

  Headers:

  ```http
  X-Cache: MISS
  ```

  ou

  ```http
  X-Cache: HIT
  ```

  ---

  ## 2. Fila de Pedidos

  Endpoint:

  ```http
  POST /pedidos
  ```

  Exemplo:

  ```json
  {
    "cliente": "Guilherme",
    "produto": "Notebook"
  }
  ```

  Resposta:

  ```json
  {
    "status": "Pedido enviado para fila",
    "pedido": {
      "cliente": "Guilherme",
      "produto": "Notebook",
      "timestamp": "...",
      "id": 123456
    }
  }
  ```

  Os pedidos são enviados para uma fila Redis e processados pelo Worker.

  ---

  ## 3. Controle de Requisições

  Endpoint:

  ```http
  GET /contador
  ```

  Limite:

  - **10 requisições por minuto por IP**

  Se ultrapassar:

  ```json
  {
    "detail": "Muitas requisições. Aguarde 1 minuto."
  }
  ```

  Status HTTP:

  ```http
  429 Too Many Requests
  ```

  ---

  # Como Executar com Docker

  ## Subir containers

  ```bash
  docker-compose up --build
  ```

  Serviços iniciados:

  - Redis → porta **6379**
  - API → porta **8000**
  - Worker → processamento em background

  ---

  ## Acessar documentação Swagger

  Abra no navegador:

  ```bash
  http://127.0.0.1:8000/docs
  ```

  ---

  # Executando Localmente

  Criar ambiente virtual:

  ```bash
  python -m venv venv
  ```

  Ativar:

  Windows:

  ```bash
  venv\Scripts\activate
  ```

  Instalar dependências:

  ```bash
  pip install -r requirements.txt
  ```

  Rodar API:

  ```bash
  uvicorn api.main:app --reload
  ```

  ---

  # Testes

  ### Testar cache

  ```http
  GET /cache
  ```

  ---

  ### Criar pedido

  ```http
  POST /pedidos
  ```

  Body:

  ```json
  {
    "cliente": "Teste",
    "produto": "Mouse"
  }
  ```

  ---

  ### Testar limite de requisições

  Acesse várias vezes:

  ```http
  GET /contador
  ```

  Após 10 chamadas:

  ```http
  429
  ```

  ---

  # Conceitos Aplicados

  Este projeto demonstra:

  - Sistemas distribuídos
  - Processamento assíncrono
  - Cache com Redis
  - Filas de mensagens
  - Rate limiting
  - APIs REST
  - Containerização com Docker

  ---

  # Autor

  **Guilherme Ramos**  
  Aluno de Engenharia de Software  
  Universidade Vassouras
```