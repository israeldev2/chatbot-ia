# 🤖 Chatbot com Inteligência Artificial

Um chatbot inteligente que permite conversar com **sites**, **PDFs** e **vídeos do YouTube** usando o poder da IA. O projeto utiliza o modelo **LLaMA 3.1 70B** da Groq para gerar respostas contextualizadas com base no conteúdo carregado.

---

## 💡 Como funciona

O usuário escolhe uma fonte de informação (site, PDF ou YouTube), o chatbot carrega e processa o conteúdo dessa fonte e, a partir daí, responde perguntas com base nesse contexto — como se você estivesse conversando diretamente com o documento ou vídeo.

---

## 🚀 Funcionalidades

- 🌐 **Conversar com Sites** — informe uma URL e faça perguntas sobre o conteúdo da página
- 📄 **Conversar com PDFs** — carregue um arquivo PDF local e interaja com seu conteúdo
- 🎥 **Conversar com YouTube** — forneça o link de um vídeo e converse sobre o que foi dito nele

---

## 🛠️ Tecnologias utilizadas

- [Python 3](https://www.python.org/)
- [LangChain](https://www.langchain.com/) — orquestração de LLMs e carregamento de documentos
- [Groq API](https://groq.com/) — inferência rápida com o modelo LLaMA 3.1 70B
- [langchain-groq](https://pypi.org/project/langchain-groq/)
- [langchain-community](https://pypi.org/project/langchain-community/)

---

## ⚙️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Instale as dependências

```bash
pip install langchain langchain-groq langchain-community pypdf youtube-transcript-api
```

### 3. Configure sua API Key da Groq

No arquivo `pj_AI.py`, substitua o valor da variável `api_key` pela sua chave:

```python
api_key = 'SUA_CHAVE_AQUI'
```

> 💡 Você pode obter sua chave gratuita em [https://console.groq.com](https://console.groq.com)

### 4. Execute o chatbot

```bash
python pj_AI.py
```

---

## 📋 Exemplo de uso

```
Bem-vindo ao chatbot

Digite 1 se você quer conversar com site
Digite 2 se você quer conversar com PDF
Digite 3 se você quer conversar com YouTube

> 1
Digite seu site: https://exemplo.com

Usuário: Do que se trata esse site?
Bot: Esse site fala sobre...
```

---

## ⚠️ Aviso de segurança

> Nunca suba sua API Key diretamente no código para repositórios públicos. Use variáveis de ambiente ou um arquivo `.env` para proteger suas credenciais.

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e distribuir.
