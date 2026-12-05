# Plena — Inteligência para sua vida financeira

A **Plena** é um protótipo de aplicação desenvolvido em Python, com o objetivo de facilitar a organização e o acompanhamento das finanças pessoais.

A proposta é reunir informações financeiras em um único ambiente, permitindo acompanhar receitas, despesas, metas e limites de gastos. A plataforma também conta com uma assistente virtual, criada para tornar as consultas financeiras mais simples e acessíveis.

Este projeto foi desenvolvido como parte de um trabalho acadêmico e representa uma primeira versão da solução proposta.

---

## Como executar o projeto

Para testar a Plena no seu computador, siga as etapas abaixo.

### 1. Pré-requisitos

Antes de começar, você precisará de:

- Python 3.11 ou superior instalado.
- Conexão com a internet para instalar as dependências.
- Um editor de código, como o Visual Studio Code (opcional).

### 2. Baixando o projeto

Baixe ou clone este repositório e extraia a pasta `Plena_Python` em um local de fácil acesso.

Abra o Prompt de Comando ou o terminal do Visual Studio Code dentro da pasta do projeto.

### 3. Criando um ambiente virtual

Recomendamos utilizar um ambiente virtual para manter as dependências do projeto organizadas.

No terminal, execute:

```bash
py -m venv .venv
.venv\Scripts\activate
```

### 4. Instalando as dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias:

```bash
python -m pip install -r requirements.txt
```

### 5. Iniciando a aplicação

Após a instalação, execute:

```bash
python -m streamlit run app.py --server.port 8503
```

A aplicação será iniciada localmente.

Caso o navegador não abra automaticamente, acesse:

**http://localhost:8503**

Para encerrar a aplicação, pressione `Ctrl + C` no terminal.

---

## Funcionalidades implementadas

O protótipo apresenta as principais funcionalidades planejadas para a Plena:

- **Painel financeiro:** visualização de saldo, receitas, despesas e gráficos por categoria.
- **Movimentações financeiras:** consulta de movimentações demonstrativas.
- **Metas e limites:** acompanhamento de objetivos financeiros e controle de gastos.
- **Assistente virtual Plena:** consultas sobre informações financeiras por meio de perguntas em linguagem natural.
- **Orientações financeiras:** respostas educativas sobre orçamento, reserva de emergência, juros compostos e cartão de crédito.
- **Sugestões de economia:** orientações baseadas nos dados financeiros disponíveis.

## Sobre a assistente virtual

A assistente Plena foi desenvolvida para facilitar a interação do usuário com suas informações financeiras.

Nesta versão, ela utiliza reconhecimento de intenções e respostas programadas em Python. Isso permite responder a perguntas e demonstrar cenários de consulta durante a utilização do protótipo.

É importante destacar que a assistente ainda não utiliza inteligência artificial generativa.

Quando não existem informações suficientes para responder a uma pergunta, o sistema informa essa limitação ao usuário.

---

## Tecnologias utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| Python | Linguagem principal do desenvolvimento |
| Streamlit | Criação da interface web |
| Pandas | Organização e manipulação dos dados |
| CSS | Personalização visual |
| HTML | Estruturação de elementos da interface |

---

## Limitações desta versão

O protótipo foi desenvolvido para demonstrar a proposta e as principais funcionalidades da Plena. Por isso, algumas integrações ainda não estão implementadas.

- Os dados financeiros são fictícios e estão definidos no arquivo `app.py`.
- Não existe conexão com o banco de dados PlenaDB (SQL Server).
- A integração real com instituições financeiras por meio do Open Finance ainda não está disponível.
- A assistente virtual utiliza respostas programadas, sem integração com IA generativa.
- O sistema ainda não possui autenticação real de usuários.
- As informações não possuem armazenamento permanente em banco de dados.

Essas funcionalidades fazem parte das possibilidades de evolução do projeto.

---

## Relação com os requisitos do projeto

O desenvolvimento do protótipo considerou os requisitos definidos durante a etapa de levantamento e análise do sistema.

| Requisito | Funcionalidade demonstrada |
|---|---|
| RF04 | Painel financeiro |
| RF05 | Consulta de movimentações |
| RF08 | Controle de limites |
| RF09 | Acompanhamento de metas |
| RF11 | Assistente virtual |
| RF12 | Sugestões de economia |

A estrutura das informações também considera o modelo conceitual desenvolvido para o banco de dados Plena
