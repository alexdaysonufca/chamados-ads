# API de Chamados de Suporte

> Projeto desenvolvido na Disciplina de Programação para Web — Curso de Análise e Desenvolvimento de Sistemas da Universidade Federal do Cariri (UFCA).

**Instituição:** Universidade Federal do Cariri (UFCA)  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Disciplina:** Programação para Web  
**Professor:** Jair Alencar  
**Tutora:** Mônica Paz  
**Estudante:** Antonio Alex Dayson Tomaz  
**Entrega:** Semana 02 (`tag: semana-02`)  


---

## 1. Objetivo do Projeto

Desenvolver uma API REST para auxiliar uma equipe de Tecnologia da Informação (TI) a registrar solicitações e acompanhar o atendimento de chamados de suporte, acompanhando o desenvolvimento incremental das videoaulas da disciplina.

### Evolução das Entregas

- **Semana 01 (`tag: semana-01`):** Estruturação da base inicial da aplicação em Python utilizando o framework **Flask** e o gerenciador de pacotes **uv**, reproduzindo a videoaula *"Criando a primeira API com Flask"* e implementando a comunicação cliente-servidor via HTTP/JSON na rota raiz (`GET /`), sem persistência em banco de dados ou cadastro de chamados.
- **Semana 02 (`tag: semana-02`):** Evolução da aplicação para implementar o **cadastro** (`POST /chamados`), a **listagem** (`GET /chamados`) e a **consulta por identificador** (`GET /chamados/{id}`) de chamados, mantendo os dados em memória (listas e dicionários Python) sem utilização de banco de dados nesta etapa.

---

## 2. Estrutura do Repositório

```text
├── src/
│   └── chamados_ads/
│       └── __init__.py # Módulo inicial gerado automaticamente pelo uv
├── .gitignore          # Ficheiros e diretórios ignorados pelo Git (.venv/, __pycache__/, etc.)
├── .python-version     # Versão do Python utilizada no projeto
├── LICENSE             # Licença do repositório
├── README.md           # Documentação institucional, endpoints e instruções de execução
├── app.py              # Código-fonte da aplicação Flask, armazenamento em memória e rotas
├── pyproject.toml      # Metadados do projeto e declaração de dependências
└── uv.lock             # Ficheiro de bloqueio com as versões exatas das dependências
```

---

## 3. Instalação das Dependências

Certifique-se de ter o **Python** e o gerenciador **[uv](https://docs.astral.sh/uv/)** instalados no ambiente.

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone https://github.com/alexdaysonufca/chamados-ads.git
   cd chamados-ads
   ```

2. Instale as dependências exatamente conforme registradas no arquivo `uv.lock`:
   ```bash
   uv sync --locked
   ```

---

## 4. Como Executar a Aplicação

### Execução no GitHub Codespaces (ou com acesso externo)
Para iniciar o servidor Flask escutando em todas as interfaces de rede na porta `5000`:
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

### Execução em Ambiente Local
Caso esteja executando diretamente em sua máquina local:
```bash
uv run flask --app app run --port=5000
```

Após iniciar, a aplicação ficará disponível em `http://localhost:5000`.

---

## 5. Endpoints Disponíveis

Todas as respostas da API são enviadas no formato **JSON** com cabeçalho `Content-Type: application/json`.

| Método | Rota | Descrição | Status HTTP |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Rota inicial para verificar se a API está em funcionamento. | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória com `id` inteiro único e `status` inicial `"aberto"`. | `201 Created` |
| `GET` | `/chamados` | Retorna a lista de todos os chamados cadastrados (ou `[]` quando vazia). | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo seu identificador numérico. | `200 OK` / `404 Not Found` |

---

## 6. Exemplos de Uso

### 6.1. Verificar Rota Inicial (`GET /`)

- **Pelo navegador:** acesse `http://localhost:5000/` (ou a URL pública encaminhada pela porta `5000` no Codespaces).
- **Pelo terminal (usando `curl`):**
  ```bash
  curl -i http://localhost:5000/
  ```

**Resposta Esperada (`200 OK`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### 6.2. Cadastrar um Chamado (`POST /chamados`)

**Requisição via `curl`:**
```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

**Corpo da Requisição (JSON):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta Esperada (`201 Created`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

### 6.3. Listar os Chamados (`GET /chamados`)

**Requisição via `curl`:**
```bash
curl -i http://localhost:5000/chamados
```

**Resposta Esperada (`200 OK`):**
```json
[
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
]
```
*(Caso nenhum chamado tenha sido cadastrado, retorna `[]`.)*

### 6.4. Consultar Chamado por Identificador (`GET /chamados/{id}`)

**Requisição via `curl`:**
```bash
curl -i http://localhost:5000/chamados/1
```

**Resposta Esperada quando encontrado (`200 OK`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

**Resposta Esperada quando não encontrado (`404 Not Found`):**
```json
{
  "mensagem": "Chamado não encontrado"
}
```