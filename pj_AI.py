import os
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.document_loaders import PyPDFLoader

api_key = os.getenv('GROQ_API_KEY')

chat = ChatGroq(model='llama-3.1-70b-versatile')

def resposta_bot(mensagens, documento):
    mensagen_systen = '''Você é um assistente amigável chamado chatbot.
    Você utiliza as seguintes informações para formular as suas respostas: {informacoes}'''
    menasgens_modelo = [('system', mensagen_systen)]
    menasgens_modelo += mensagens
    template = ChatPromptTemplate.from_messages(menasgens_modelo)
    chain = template | chat
    return chain.invoke({'informacoes': documento}).content

def carrega_site():
    url_site = input('Digite seu site: ')
    loader = WebBaseLoader(url_site)
    lista_documentos = loader.load()
    documento = ''
    for doc in lista_documentos:
        documento += doc.page_content
    return documento

def carrega_pdf():
    caminho = input('Digite o caminho do PDF: ')
    loader = PyPDFLoader(caminho)
    lista_documentos = loader.load()
    documento = ''
    for doc in lista_documentos:
        documento += doc.page_content
    return documento

def carrega_youtube():
    url_youtube = input('Digite a URL do vídeo do YouTube: ')
    try:
        loader = YoutubeLoader.from_youtube_url(url_youtube, language='pt')
        lista_documentos = loader.load()
        documento = ''
        for doc in lista_documentos:
            documento += doc.page_content
        return documento
    except ValueError as e:
        print(f"Erro ao carregar o vídeo do YouTube: {e}")
        return None

print('Bem-vindo ao chatbot')

texto_selecao = '''
Digite 1 se você quer conversar com site
Digite 2 se você quer conversar com PDF
Digite 3 se você quer conversar com YouTube
'''
while True:
    selecao = input(texto_selecao)
    if selecao == '1':
        documento = carrega_site()
        break
    if selecao == '2':
        documento = carrega_pdf()
        break
    if selecao == '3':
        documento = carrega_youtube()
        if documento:  # Apenas continua se a URL foi válida
            break
        else:
            print("Tente novamente fornecendo uma URL válida.")
    else:
        print('Digite um número de 1 a 3')

mensagens = []
while True:
    pergunta = input('Usuário: ')
    if pergunta.lower() == 'x':
        break
    mensagens.append(('user', pergunta))
    resposta = resposta_bot(mensagens, documento)
    mensagens.append(('assistant', resposta))
    print(f'Bot: {resposta}')

print('Muito obrigado por usar o chatbot')
print(mensagens)
