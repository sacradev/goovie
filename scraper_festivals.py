# scraper_festivals.py
"""
Web scraping de vencedores de festivais de cinema (Wikipedia EN)
"""

import requests
from bs4 import BeautifulSoup
from config import HEADERS_SCRAPING


def get_festival_winners(festival, year):
    """
    Busca vencedores de festivais na Wikipedia (inglês).
    
    Args:
        festival (str): 'oscar', 'golden_globe' ou 'cannes'
        year (int): Ano do festival
    
    Returns:
        dict: Categorias e vencedores ou mensagens de erro
    """
    
    # URLs dos festivais (Wikipedia EN)
    urls = {
        "oscar": f"https://en.wikipedia.org/wiki/{year + 1}_Academy_Awards",
        "golden_globe": f"https://en.wikipedia.org/wiki/{year + 1}_Golden_Globe_Awards",
        "cannes": f"https://en.wikipedia.org/wiki/{year}_Cannes_Film_Festival"
    }
    
    # Mapeamento de categorias (EN → PT)
    categories_map = {
        "oscar": {
            "Best Picture": "Melhor Filme",
            "Best Director": "Melhor Diretor",
            "Best Actor": "Melhor Ator",
            "Best Actress": "Melhor Atriz",
            "Best Supporting Actor": "Melhor Ator Coadjuvante",
            "Best Supporting Actress": "Melhor Atriz Coadjuvante",
            "Best Animated Feature": "Melhor Animação"
        },
        "golden_globe": {
            "Best Motion Picture – Drama": "Melhor Filme Dramático",
            "Best Director": "Melhor Diretor",
            "Best Actor – Motion Picture Drama": "Melhor Ator - Drama",
            "Best Actress – Motion Picture Drama": "Melhor Atriz - Drama",
            "Best Supporting Actor": "Melhor Ator Coadjuvante",
            "Best Supporting Actress": "Melhor Atriz Coadjuvante",
            "Best Animated Feature Film": "Melhor Animação"
        },
        "cannes": {
            "Palme d'Or": "Palma de Ouro",
            "Best Director": "Melhor Diretor",
            "Best Actor": "Melhor Ator",
            "Best Actress": "Melhor Atriz"
        }
    }
    
    if festival not in urls:
        return {"erro": "Festival não reconhecido. Use: oscar, golden_globe ou cannes"}
    
    # Caso especial: Cannes 2020 foi cancelado
    if festival == "cannes" and year == 2020:
        return {"aviso": "O Festival de Cannes 2020 foi cancelado devido à pandemia."}
    
    url = urls[festival]
    
    try:
        print(f"🔍 Buscando em: {url}")
        response = requests.get(url, headers=HEADERS_SCRAPING, timeout=15)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        winners = {}
        
        # Estratégia de scraping por tabelas
        winners = scrape_by_tables(soup, festival, categories_map[festival])
        
        # Se não encontrou, tenta método alternativo
        if not winners:
            winners = scrape_by_headings(soup, festival, categories_map[festival])
        
        if winners:
            return winners
        else:
            return {"aviso": "Nenhum vencedor encontrado. A estrutura da página pode ter mudado."}
    
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return {"erro": f"Página não encontrada para {festival} {year}. Verifique o ano."}
        return {"erro": f"Erro HTTP: {e}"}
    
    except requests.exceptions.RequestException as e:
        return {"erro": f"Erro de conexão: {e}"}
    
    except Exception as e:
        return {"erro": f"Erro inesperado: {e}"}


def scrape_by_tables(soup, festival, categories):
    """
    Tenta extrair vencedores de tabelas HTML.
    
    Args:
        soup: Objeto BeautifulSoup
        festival (str): Nome do festival
        categories (dict): Mapeamento de categorias
    
    Returns:
        dict: Vencedores encontrados
    """
    winners = {}
    tables = soup.find_all('table', class_='wikitable')
    
    for table in tables:
        rows = table.find_all('tr')
        
        for row in rows:
            cells = row.find_all(['th', 'td'])
            
            if len(cells) >= 2:
                category_text = cells[0].get_text(strip=True)
                winner_cell = cells[1]
                
                # Verifica se corresponde a alguma categoria
                for cat_en, cat_pt in categories.items():
                    if cat_en.lower() in category_text.lower():
                        # Extrai o vencedor (primeiro link ou texto em negrito)
                        winner = extract_winner_from_cell(winner_cell)
                        if winner:
                            winners[cat_pt] = winner
                        break
    
    return winners


def scrape_by_headings(soup, festival, categories):
    """
    Método alternativo: busca por títulos (h2, h3) e seções.
    
    Args:
        soup: Objeto BeautifulSoup
        festival (str): Nome do festival
        categories (dict): Mapeamento de categorias
    
    Returns:
        dict: Vencedores encontrados
    """
    winners = {}
    
    for cat_en, cat_pt in categories.items():
        # Busca cabeçalhos que contenham a categoria
        heading = soup.find(['h2', 'h3', 'h4'], string=lambda t: t and cat_en in t)
        
        if heading:
            # Pega o próximo elemento relevante
            next_elem = heading.find_next(['p', 'ul', 'li', 'td'])
            
            if next_elem:
                winner = extract_winner_from_cell(next_elem)
                if winner:
                    winners[cat_pt] = winner
    
    return winners


def extract_winner_from_cell(cell):
    """
    Extrai o nome do vencedor de uma célula HTML.
    
    Args:
        cell: Elemento BeautifulSoup (td, li, p)
    
    Returns:
        str or None: Nome do vencedor limpo
    """
    # Tenta encontrar texto em negrito/itálico (geralmente o vencedor)
    winner_tag = cell.find(['b', 'i', 'strong'])
    
    if winner_tag:
        winner = winner_tag.get_text(strip=True)
    else:
        # Se não tem formatação, pega o primeiro link
        link = cell.find('a')
        if link:
            winner = link.get_text(strip=True)
        else:
            # Último recurso: pega todo o texto
            winner = cell.get_text(strip=True).split('\n')[0]
    
    # Limpa texto indesejado
    if winner:
        winner = winner.replace('[', '').replace(']', '').strip()
        # Remove números de referência
        winner = ''.join([c for c in winner if not c.isdigit() or c in winner[:3]])
        return winner if len(winner) > 2 else None
    
    return None


def get_oscar_winners(year):
    """Atalho para buscar vencedores do Oscar"""
    return get_festival_winners("oscar", year)


def get_golden_globe_winners(year):
    """Atalho para buscar vencedores do Globo de Ouro"""
    return get_festival_winners("golden_globe", year)


def get_cannes_winners(year):
    """Atalho para buscar vencedores de Cannes"""
    return get_festival_winners("cannes", year)