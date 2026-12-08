# Registro dos Testes Manuais do CRUD pela Swagger UI

Este documento registra a execução do roteiro obrigatório de testes manuais do CRUD de chamados em memória realizado diretamente pela interface **Swagger UI** (`/apidocs/`), gerada com **Flasgger** (Swagger 2.0).

## Ambiente e Condições da Execução

- **Servidor:** Flask `3.1.3` + Flasgger `0.9.7.1` executando em Python `3.14.10` (gerenciado com `uv`).
- **Comando de inicialização:** `uv run flask --app app run --port=5000 --no-reload`
- **URL da Swagger UI:** `http://127.0.0.1:5000/apidocs/`
- **URL da especificação Swagger 2.0:** `http://127.0.0.1:5000/apispec_1.json`
- **Condições:** Servidor recém-iniciado, sem edição de código durante toda a sequência para preservar o estado em memória.
- **IDs utilizados dinamicamente:** Os IDs retornados nos cadastros do Passo 2 foram **`2`** (`id_1`) e **`3`** (`id_2`), utilizados exatamente conforme retornados pela API em todos os passos subsequentes. *(Observação: um registro preliminar `id = 1` criado durante o ajuste inicial do campo de exemplo da Swagger UI foi removido via `DELETE /chamados/1` com status `204` antes do início dos dois cadastros do Passo 2.)*

---

## Resumo Geral dos Resultados

| Passo | Cenário Testado | Operação Executada | Status Esperado | Status Observado | Situação |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **1** | Listar sem registros | `GET /chamados` | `200` | `200` | ✅ Sucesso |
| **2** | Cadastrar dois chamados diferentes | `POST /chamados` (×2) | `201` / `201` | `201` / `201` | ✅ Sucesso |
| **3** | Listar os chamados | `GET /chamados` | `200` | `200` | ✅ Sucesso |
| **4** | Consultar cada chamado pelo ID | `GET /chamados/2` e `GET /chamados/3` | `200` / `200` | `200` / `200` | ✅ Sucesso |
| **5** | Atualizar o primeiro chamado | `PUT /chamados/2` | `200` | `200` | ✅ Sucesso |
| **6** | Consultar os dois chamados novamente | `GET /chamados/2` e `GET /chamados/3` | `200` / `200` | `200` / `200` | ✅ Sucesso |
| **7** | Excluir o primeiro chamado | `DELETE /chamados/2` | `204` | `204` | ✅ Sucesso |
| **8** | Consultar o chamado excluído | `GET /chamados/2` | `404` | `404` | ✅ Sucesso |
| **9** | Listar novamente | `GET /chamados` | `200` | `200` | ✅ Sucesso |
| **10** | Atualizar e excluir um ID inexistente | `PUT /chamados/999` e `DELETE /chamados/999` | `404` / `404` | `404` / `404` | ✅ Sucesso |

---

## Detalhamento dos Cenários

### Passo 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON vazio (`[]`).
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  []
  ```

- **Indicação:** **Sucesso**

---

### Passo 2 — Cadastrar dois chamados diferentes

#### 2.1. Primeiro cadastro (`id_1`)

- **Operação executada:** `POST /chamados`
- **JSON enviado:**

  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```

- **Resultado esperado:** HTTP `201`, chamado criado com ID único e `status` inicial `"aberto"`.
- **Status observado:** `201 CREATED`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora do laboratório não aparece na rede.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
  ```

- **Indicação:** **Sucesso** (ID retornado: `2`, status inicial: `"aberto"`).

#### 2.2. Segundo cadastro (`id_2`)

- **Operação executada:** `POST /chamados`
- **JSON enviado:**

  ```json
  {
    "titulo": "Erro ao acessar o sistema acadêmico",
    "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```

- **Resultado esperado:** HTTP `201`, chamado criado com ID distinto do primeiro e `status` inicial `"aberto"`.
- **Status observado:** `201 CREATED`
- **Resultado observado:**

  ```json
  {
    "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Erro ao acessar o sistema acadêmico"
  }
  ```

- **Indicação:** **Sucesso** (ID retornado: `3`, distinto de `2`, status inicial: `"aberto"`).

---

### Passo 3 — Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo os dois registros cadastrados.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "A impressora do laboratório não aparece na rede.",
      "id": 2,
      "prioridade": "media",
      "solicitante": "Ana",
      "status": "aberto",
      "titulo": "Impressora sem conexão"
    },
    {
      "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Erro ao acessar o sistema acadêmico"
    }
  ]
  ```

- **Indicação:** **Sucesso**

---

### Passo 4 — Consultar cada chamado pelo ID

#### 4.1. Consulta do primeiro chamado (`id = 2`)

- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e dados correspondentes ao primeiro chamado.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora do laboratório não aparece na rede.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
  ```

- **Indicação:** **Sucesso**

#### 4.2. Consulta do segundo chamado (`id = 3`)

- **Operação executada:** `GET /chamados/3`
- **Resultado esperado:** HTTP `200` e dados correspondentes ao segundo chamado.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  {
    "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Erro ao acessar o sistema acadêmico"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 5 — Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/2`
- **JSON enviado:**

  ```json
  {
    "titulo": "Impressora sem conexão na rede",
    "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
    "solicitante": "Ana Paula",
    "status": "em andamento",
    "prioridade": "alta"
  }
  ```

- **Resultado esperado:** HTTP `200`, mesmo ID (`2`) e campos editáveis atualizados.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Ana Paula",
    "status": "em andamento",
    "titulo": "Impressora sem conexão na rede"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 6 — Consultar os dois chamados novamente

#### 6.1. Consulta do primeiro chamado (`id = 2`)

- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `200` com os campos atualizados preservados.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora foi reiniciada e está sendo testada pela equipe de TI.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Ana Paula",
    "status": "em andamento",
    "titulo": "Impressora sem conexão na rede"
  }
  ```

- **Indicação:** **Sucesso**

#### 6.2. Consulta do segundo chamado (`id = 3`)

- **Operação executada:** `GET /chamados/3`
- **Resultado esperado:** HTTP `200` com o segundo chamado preservado sem alterações.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  {
    "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Erro ao acessar o sistema acadêmico"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 7 — Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/2`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status observado:** `204 NO CONTENT`
- **Resultado observado:** *(sem corpo / resposta vazia)*
- **Indicação:** **Sucesso**

---

### Passo 8 — Consultar o chamado excluído

- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que o chamado não foi encontrado.
- **Status observado:** `404 NOT FOUND`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 9 — Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado (`id = 3`).
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Erro ao acessar o sistema acadêmico"
    }
  ]
  ```

- **Indicação:** **Sucesso**

---

### Passo 10 — Atualizar e excluir um ID inexistente

#### 10.1. Tentativa de atualização com ID inexistente (`id = 999`)

- **Operação executada:** `PUT /chamados/999`
- **JSON enviado:**

  ```json
  {
    "titulo": "Chamado inexistente",
    "descricao": "Tentativa de atualização de ID inexistente.",
    "solicitante": "Suporte",
    "status": "fechado",
    "prioridade": "baixa"
  }
  ```

- **Resultado esperado:** HTTP `404` com mensagem JSON, sem alterar os registros existentes.
- **Status observado:** `404 NOT FOUND`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

- **Indicação:** **Sucesso**

#### 10.2. Tentativa de exclusão com ID inexistente (`id = 999`)

- **Operação executada:** `DELETE /chamados/999`
- **Resultado esperado:** HTTP `404` com mensagem JSON, sem alterar os registros existentes.
- **Status observado:** `404 NOT FOUND`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

- **Indicação:** **Sucesso**

#### 10.3. Verificação de integridade dos registros existentes

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` confirmando que o registro existente (`id = 3`) permaneceu inalterado.
- **Status observado:** `200 OK`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "Usuário recebe erro 500 ao tentar emitir histórico.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Erro ao acessar o sistema acadêmico"
    }
  ]
  ```

- **Indicação:** **Sucesso**

---

## Verificações Complementares da Documentação

- **Rota inicial (`GET /`) pela Swagger UI:** retornou `200 OK` (`Content-Type: application/json`, `Content-Length: 48`) com `{"mensagem": "API de chamados em funcionamento"}` — **Sucesso**.
- **Interface Swagger UI (`/apidocs/`):** exibiu todas as 6 operações agrupadas nas tags `Status` e `Chamados`, com parâmetros, schemas, campos obrigatórios, exemplos e códigos de resposta — **Sucesso**.
- **Especificação JSON (`/apispec_1.json`):** retornou `200 OK` (`Content-Type: application/json`, `Content-Length: 5533`) com JSON válido no padrão `"swagger": "2.0"` — **Sucesso**.

---

## Evidências da Inspeção via Chrome DevTools MCP (Network e Console)

Além da execução visual pela interface Swagger UI, a sessão foi auditada diretamente pelas ferramentas do **Chrome DevTools MCP**:

- **Aba Network (`list_network_requests` / `get_network_request`):**
  - Confirmou todas as requisições na sequência exata (`GET /apispec_1.json` → `200`, `GET /chamados` → `200`, `POST /chamados` ×2 → `201`, `GET /chamados` → `200`, `GET /chamados/2` e `3` → `200`, `PUT /chamados/2` → `200`, `GET /chamados/2` e `3` → `200`, `DELETE /chamados/2` → `204`, `GET /chamados/2` → `404`, `GET /chamados` → `200`, `PUT /chamados/999` → `404`, `DELETE /chamados/999` → `404`, `GET /chamados` → `200`, `GET /` → `200`).
  - Confirmou `Content-Type: application/json` em todas as respostas com corpo JSON e corpo rigorosamente vazio (`<empty response>`) no `DELETE /chamados/2` (`204 No Content`).
- **Aba Console (`list_console_messages`):**
  - Apenas os 3 erros HTTP `404 (NOT FOUND)` esperados pelos Passos 8, 10.1 e 10.2 foram registrados durante as operações CRUD. Nenhum erro inesperado de JavaScript impactou a execução na Swagger UI.
