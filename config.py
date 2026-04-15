# config.py
"""
Configurações da aplicação Roleta de Filmes
"""

import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# API Key do TMDB (The Movie Database)
API_KEY = os.getenv('TMDB_API_KEY')

# Verifica se a API key foi configurada
if not API_KEY:
    print("⚠️  ERRO: API Key não encontrada!")
    print("Crie um arquivo .env na raiz do projeto com:")
    print("TMDB_API_KEY=sua_chave_aqui")
    exit(1)

# Versão da aplicação
VERSION = "v.3.0"
APP_NAME = "GOOVIE"

# URL base da API do TMDB
BASE_URL = "https://api.themoviedb.org/3"

# Dicionário de gêneros (ID do TMDB)
GENEROS = {
    "ação": 28,
    "aventura": 12,
    "fantasia": 14,
    "ficção científica": 878,
    "terror": 27,
    "comédia": 35,
    "romance": 10749,
    "drama": 18,
    "crime": 80,
    "mistério": 9648,
    "thriller": 53,
    "animação": 16,
    "família": 10751
}

# Headers para web scraping
HEADERS_SCRAPING = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}