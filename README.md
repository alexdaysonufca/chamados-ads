# API de Chamados de Suporte

> Projeto desenvolvido na Disciplina de Programação para Web — Curso de Análise e Desenvolvimento de Sistemas da Universidade Federal do Cariri (UFCA).

**Instituição:** Universidade Federal do Cariri (UFCA)  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Disciplina:** Programação para Web  
**Professor:** Jair Alencar  
**Tutora:** Mônica Paz  
**Estudante:** Antonio Alex Dayson Tomaz  
**Entrega:** CRUD completo em memória, documentação com Flasgger (Swagger 2.0) e testes manuais  

---

## 1. Objetivo do Projeto

Desenvolver uma API REST para auxiliar uma equipe de Tecnologia da Informação (TI) a registrar solicitações e acompanhar o atendimento de chamados de suporte, acompanhando o desenvolvimento incremental das videoaulas da disciplina.

### Evolução das Entregas

- **Semana 01 (`tag: semana-01`):** Estruturação da base inicial da aplicação em Python utilizando o framework **Flask** e o gerenciador de pacotes **uv**, reproduzindo a videoaula *"Criando a primeira API com Flask"* e implementando a comunicação cliente-servidor via HTTP/JSON na rota raiz (`GET /`), sem persistência em banco de dados ou cadastro de chamados.
- **Semana 02 (`tag: semana-02`):** Evolução da aplicação para implementar o **cadastro** (`POST /chamados`), a **listagem** (`GET /chamados`) e a **consulta por identificador** (`GET /chamados/{id}`) de chamados, mantendo os dados em memória (listas e dicionários Python) sem utilização de banco de dados nesta etapa.
- **Semana 03 - Etapa Atual (CRUD Completo e Documentação com Flasgger):** Conclusão do CRUD em memória com a implementação da **atualização** (`PUT /chamados/{id}`) e da **exclusão** (`DELETE /chamados/{id}`), documentação interativa de todas as operações com **Flasgger (Swagger 2.0)** em `/apidocs/` e `/apispec_1.json`, e execução/registro dos testes manuais pela Swagger UI em `TESTES.md`.

---

## 2. Estrutura do Repositório

```text
├── src/
│   └── chamados_ads/
│       └── __init__.py    # Módulo inicial gerado automaticamente pelo uv
├── .gitignore             # Ficheiros e diretórios ignorados pelo Git (.venv/, __pycache__/, etc.)
├── .markdownlintignore    # Arquivos ignorados pelo linter Markdown (ex.: LICENSE)
├── .python-version        # Versão do Python utilizada no projeto
├── LICENSE                # Licença do repositório
├── README.md              # Documentação institucional, endpoints e instruções de execução
├── TESTES.md              # Registro dos resultados dos testes manuais executados pela Swagger UI
├── app.py                 # Código-fonte da aplicação Flask, CRUD em memória e documentação Flasgger
├── pyproject.toml         # Metadados do projeto e declaração de dependências (Flask e Flasgger)
├── requirements.txt       # Lista de dependências exportada do uv.lock para instalação com pip/uv
└── uv.lock                # Ficheiro de bloqueio com as versões exatas das dependências
```

---

## 3. Instalação das Dependências

Certifique-se de ter o **Python** e o gerenciador **[uv](https://docs.astral.sh/uv/)** instalados no ambiente.

1. Clone o repositório e acesse a pasta do projeto:

   ```bash
   git clone https://github.com/alexdaysonufca/chamados-ads.git
   cd chamados-ads
   ```

2. Instale as dependências exatamente conforme registradas no arquivo `uv.lock` (incluindo **Flask** e **Flasgger**):

   ```bash
   uv sync --locked
   ```

   *(Para referência, a biblioteca de documentação interativa foi adicionada ao projeto com `uv add flasgger`.)*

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

Após iniciar, os principais endereços ficarão disponíveis em:

- **Rota inicial da API:** `http://localhost:5000/`
- **Documentação interativa (Swagger UI):** `http://localhost:5000/apidocs/`
- **Especificação Swagger 2.0 (JSON):** `http://localhost:5000/apispec_1.json`

> **Observação:** Os dados continuam armazenados apenas em memória; reiniciar ou recarregar o servidor limpa os registros cadastrados.

---

## 5. Endpoints Disponíveis

Todas as respostas da API são enviadas no formato **JSON** com cabeçalho `Content-Type: application/json`.

| Método | Rota | Descrição | Status HTTP |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Rota inicial para verificar se a API está em funcionamento. | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória com `id` inteiro único e `status` inicial `"aberto"`. | `201 Created` |
| `GET` | `/chamados` | Retorna a lista de todos os chamados cadastrados (ou `[]` quando vazia). | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo seu identificador numérico. | `200 OK` / `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os campos editáveis (`titulo`, `descricao`, `solicitante`, `status` e `prioridade`) de um chamado existente, preservando o `id`. | `200 OK` / `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente em memória (sem corpo na resposta). | `204 No Content` / `404 Not Found` |

### Endereços da Documentação (Flasgger / Swagger 2.0)

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/apidocs/` | Interface interativa **Swagger UI** para consultar e testar todas as rotas da API. |
| `GET` | `/apispec_1.json` | Especificação completa da API em formato JSON (**Swagger 2.0**). |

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

### 6.5. Atualizar um Chamado (`PUT /chamados/{id}`)

**Requisição via `curl`:**

```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão na rede",
    "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
    "solicitante": "Ana Paula",
    "status": "em andamento",
    "prioridade": "alta"
  }'
```

**Corpo da Requisição (JSON):**

```json
{
  "titulo": "Impressora sem conexão na rede",
  "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
  "solicitante": "Ana Paula",
  "status": "em andamento",
  "prioridade": "alta"
}
```

**Resposta Esperada quando encontrado (`200 OK`):**

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão na rede",
  "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
  "solicitante": "Ana Paula",
  "prioridade": "alta",
  "status": "em andamento"
}
```

**Resposta Esperada quando não encontrado (`404 Not Found`):**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### 6.6. Excluir um Chamado (`DELETE /chamados/{id}`)

**Requisição via `curl`:**

```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

**Resposta Esperada quando encontrado (`204 No Content`):**

- Status HTTP `204 No Content`, **sem corpo** na resposta.

**Resposta Esperada quando não encontrado (`404 Not Found`):**

```json
{
  "mensagem": "Chamado não encontrado"
}
```

---

## 7. Documentação Interativa e Testes Manuais

- A documentação completa da API foi configurada com **Flasgger** no padrão **Swagger 2.0**, organizando as rotas nas tags **`Status`** (`GET /`) e **`Chamados`** (`POST`, `GET`, `GET /{chamado_id}`, `PUT /{chamado_id}` e `DELETE /{chamado_id}`), incluindo parâmetros de caminho, contratos JSON com campos obrigatórios e exemplos, e códigos de resposta previstos.
- Para explorar e testar as operações diretamente pelo navegador, inicie o servidor e acesse **`http://localhost:5000/apidocs/`**. A especificação em JSON pode ser obtida em **`http://localhost:5000/apispec_1.json`**.
- O roteiro completo de testes manuais do CRUD executado pela Swagger UI, contendo os JSONs enviados, os resultados esperados e os retornos observados em cada passo, está registrado em [`TESTES.md`](./TESTES.md).
