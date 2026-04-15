# api_tmdb.py
"""
Funções para interação com a API do TMDB (The Movie Database)
"""

import requests
import datetime
from config import API_KEY, BASE_URL


def buscar_filmes_populares(pagina=1):
    """
    Busca filmes populares do momento.
    
    Args:
        pagina (int): Número da página (padrão: 1)
    
    Returns:
        list: Lista de filmes ou lista vazia em caso de erro
    """
    url = f"{BASE_URL}/movie/popular?api_key={API_KEY}&language=pt-BR&page={pagina}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get('results', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar filmes populares: {e}")
        return []


def buscar_filmes_por_genero(genero_id, ano_inicio=None, ano_fim=None, nota_minima=None):
    """
    Busca filmes por gênero com filtros opcionais.
    
    Args:
        genero_id (int): ID do gênero (ex: 28 para Ação)
        ano_inicio (int, optional): Ano inicial
        ano_fim (int, optional): Ano final
        nota_minima (float, optional): Nota mínima
    
    Returns:
        list: Lista de filmes
    """
    url = f"{BASE_URL}/discover/movie?api_key={API_KEY}&language=pt-BR&sort_by=vote_average.desc&vote_count.gte=100&with_genres={genero_id}"
    
    if ano_inicio:
        url += f"&primary_release_date.gte={ano_inicio}-01-01"
    if ano_fim:
        url += f"&primary_release_date.lte={ano_fim}-12-31"
    if nota_minima:
        url += f"&vote_average.gte={nota_minima}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get('results', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar filmes por gênero: {e}")
        return []


def buscar_pessoa(nome):
    """
    Busca uma pessoa (ator/diretor) pelo nome.
    
    Args:
        nome (str): Nome da pessoa
    
    Returns:
        int or None: ID da pessoa ou None se não encontrado
    """
    url = f"{BASE_URL}/search/person?api_key={API_KEY}&language=pt-BR&query={nome}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data['results']:
            return data['results'][0]['id']
        else:
            print(f"❌ Pessoa '{nome}' não encontrada.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar pessoa: {e}")
        return None


def buscar_filmes_por_ator(id_ator, limpar_superastros=False):
    """
    Busca filmografia de um ator.
    
    Args:
        id_ator (int): ID do ator
        limpar_superastros (bool): Se True, filtra por duração >= 60min e votos >= 100
    
    Returns:
        list: Lista de filmes
    """
    url = f"{BASE_URL}/person/{id_ator}/combined_credits?api_key={API_KEY}&language=pt-BR"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Filtra apenas filmes (não séries)
        filmes = [f for f in data.get('cast', []) if f.get('media_type') == 'movie']
        
        # Se ativou limpeza para superastros
        if limpar_superastros:
            print("⏳ Filtrando filmografia...")
            filmes_limpos = []
            for filme in filmes:
                detalhes = buscar_detalhes_filme(filme['id'])
                if detalhes and detalhes.get('runtime', 0) >= 60 and detalhes.get('vote_count', 0) >= 100:
                    filmes_limpos.append(detalhes)
            filmes = filmes_limpos
        
        # Ordena por nota
        filmes.sort(key=lambda x: x.get('vote_average', 0), reverse=True)
        return filmes
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar filmografia: {e}")
        return []


def buscar_filmes_por_diretor(id_diretor, limpar_superastros=False):
    """
    Busca filmografia de um diretor.
    
    Args:
        id_diretor (int): ID do diretor
        limpar_superastros (bool): Filtra por duração/votos
    
    Returns:
        list: Lista de filmes
    """
    url = f"{BASE_URL}/person/{id_diretor}/combined_credits?api_key={API_KEY}&language=pt-BR"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Filtra apenas filmes onde a pessoa é diretora
        filmes = [f for f in data.get('crew', []) if f.get('job') == 'Director' and f.get('media_type') == 'movie']
        
        if limpar_superastros:
            print("⏳ Filtrando filmografia...")
            filmes_limpos = []
            for filme in filmes:
                detalhes = buscar_detalhes_filme(filme['id'])
                if detalhes and detalhes.get('runtime', 0) >= 60 and detalhes.get('vote_count', 0) >= 100:
                    filmes_limpos.append(detalhes)
            filmes = filmes_limpos
        
        filmes.sort(key=lambda x: x.get('vote_average', 0), reverse=True)
        return filmes
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar filmografia do diretor: {e}")
        return []


def buscar_detalhes_filme(id_filme):
    """
    Busca detalhes completos de um filme.
    
    Args:
        id_filme (int): ID do filme
    
    Returns:
        dict or None: Dados do filme ou None
    """
    url = f"{BASE_URL}/movie/{id_filme}?api_key={API_KEY}&language=pt-BR"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def buscar_filmes_por_duracao(min_duracao, max_duracao):
    """
    Busca filmes por duração (em minutos).
    
    Args:
        min_duracao (int): Duração mínima
        max_duracao (int): Duração máxima
    
    Returns:
        list: Lista de filmes
    """
    url = f"{BASE_URL}/discover/movie?api_key={API_KEY}&language=pt-BR&sort_by=vote_average.desc&vote_count.gte=50&with_runtime.gte={min_duracao}&with_runtime.lte={max_duracao}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get('results', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar filmes por duração: {e}")
        return []


def buscar_estreias(tipo='mes'):
    """
    Busca próximas estreias.
    
    Args:
        tipo (str): 'mes' ou 'ano'
    
    Returns:
        list: Lista de filmes
    """
    hoje = datetime.date.today()
    filmes_encontrados = []
    
    try:
        # Busca em múltiplas páginas
        for pagina in range(1, 5):
            url = f"{BASE_URL}/movie/upcoming?api_key={API_KEY}&language=pt-BR&page={pagina}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            filmes_encontrados.extend(data.get('results', []))
        
        # Filtra apenas filmes em inglês
        filmes_encontrados = [f for f in filmes_encontrados if f.get('original_language') == 'en']
        
        # Filtra por período
        if tipo == 'mes':
            filmes_filtrados = [
                f for f in filmes_encontrados 
                if f.get('release_date') and 
                datetime.date.fromisoformat(f['release_date']).month == hoje.month and
                datetime.date.fromisoformat(f['release_date']) > hoje
            ]
        else:  # ano
            fim_ano = datetime.date(hoje.year, 12, 31)
            filmes_filtrados = [
                f for f in filmes_encontrados
                if f.get('release_date') and
                datetime.date.fromisoformat(f['release_date']) > hoje and
                datetime.date.fromisoformat(f['release_date']) <= fim_ano
            ]
        
        return filmes_filtrados
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar estreias: {e}")
        return []