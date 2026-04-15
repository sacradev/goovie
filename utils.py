# utils.py
"""
Funções utilitárias para exibição de filmes
"""

def exibir_filme_sorteado(filme, ano_escolhido=None, ano_real=None):
    """
    Exibe os detalhes de um filme sorteado.
    
    Args:
        filme (dict): Dicionário com dados do filme da API TMDB
        ano_escolhido (str, optional): Ano que o usuário pediu
        ano_real (str, optional): Ano real do filme sorteado (se diferente)
    """
    # CORRIGIDO: Ordem correta dos títulos
    titulo_original = filme.get('original_title', 'Título original não encontrado')
    titulo_traduzido = filme.get('title', 'Título não encontrado')
    ano = filme.get('release_date', 'Ano não encontrado')[:4] if filme.get('release_date') else 'Ano não encontrado'
    nota = filme.get('vote_average', 'Nota não encontrada')
    
    print("\n" + "="*50)
    print("🎬 FILME SORTEADO")
    print("="*50)
    
    if ano_escolhido and ano_real and ano_escolhido != ano_real:
        print(f"⚠️  Nenhum filme encontrado em {ano_escolhido}.")
        print(f"    Sorteando filme de {ano_real}...\n")
    
    print(f"📽️  Título Original: {titulo_original}")
    print(f"🇧🇷 Título Traduzido: {titulo_traduzido}")
    print(f"📅 Ano: {ano}")
    print(f"⭐ Nota Média: {nota}")
    print("="*50 + "\n")


def exibir_lista_de_filmes(filmes, limite=None, titulo_lista="--- Filmes Encontrados ---"):
    """
    Exibe uma lista de filmes formatada.
    
    Args:
        filmes (list): Lista de dicionários com dados dos filmes
        limite (int, optional): Quantidade máxima de filmes a exibir
        titulo_lista (str): Título personalizado para a lista
    """
    if not filmes:
        print("\n❌ Nenhum filme encontrado.")
        return
    
    if limite:
        filmes_a_exibir = filmes[:limite]
    else:
        filmes_a_exibir = filmes
    
    print("\n" + "="*60)
    print(f"🎥 {titulo_lista}")
    print("="*60)
    
    for i, filme in enumerate(filmes_a_exibir, 1):
        # CORRIGIDO: Ordem correta dos títulos
        titulo_original = filme.get('original_title', 'Título original não encontrado')
        titulo_traduzido = filme.get('title', 'Título não encontrado')
        nota = filme.get('vote_average', 'N/A')
        ano = filme.get('release_date', '')[:4] if filme.get('release_date') else 'N/A'
        
        print(f"{i:2d}. {titulo_original}")
        print(f"    └─ 🇧🇷 {titulo_traduzido}")
        print(f"    └─ 📅 {ano} | ⭐ {nota}")
        
        if i < len(filmes_a_exibir):
            print()
    
    print("="*60 + "\n")


def exibir_vencedores_festival(festival_nome, ano, vencedores):
    """
    Exibe os vencedores de um festival de cinema.
    
    Args:
        festival_nome (str): Nome do festival (Oscar, Globo de Ouro, etc)
        ano (int): Ano do festival
        vencedores (dict): Dicionário com categorias e vencedores
    """
    if isinstance(vencedores, dict) and "erro" in vencedores:
        print(f"\n❌ {vencedores['erro']}")
        return
    
    if isinstance(vencedores, dict) and "aviso" in vencedores:
        print(f"\n⚠️  {vencedores['aviso']}")
        return
    
    if isinstance(vencedores, str):
        print(f"\n📢 {vencedores}")
        return
    
    print("\n" + "="*70)
    print(f"🏆 {festival_nome.upper()} - {ano}")
    print("="*70)
    
    if not vencedores:
        print("❌ Nenhum vencedor encontrado.")
    else:
        for categoria, vencedor in vencedores.items():
            print(f"\n🎭 {categoria}")
            print(f"   └─ {vencedor}")
    
    print("\n" + "="*70 + "\n")


def limpar_tela():
    """Limpa a tela do terminal (multiplataforma)"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    """Pausa a execução até o usuário pressionar Enter"""
    input("\n⏸️  Pressione ENTER para continuar...")


def exibir_menu_principal(versao):
    """
    Exibe o menu principal da aplicação.
    
    Args:
        versao (str): Versão da aplicação
    """
    print("\n" + "="*50)
    print(f"🎬 GOOVIE - ROLETA DE FILMES DINÂMICA {versao}")
    print("="*50)
    print("1️⃣  - Sortear filme popular")
    print("2️⃣  - Filtros avançados")
    print("3️⃣  - Festivais de Cinema")
    print("4️⃣  - Próximas estreias")
    print("0️⃣  - Sair")
    print("="*50)


def exibir_menu_filtros():
    """Exibe o menu de filtros avançados"""
    print("\n" + "="*50)
    print("🔍 FILTROS AVANÇADOS")
    print("="*50)
    print("1️⃣  - Por Gênero")
    print("2️⃣  - Por Ator/Atriz")
    print("3️⃣  - Por Diretor")
    print("4️⃣  - Por Duração")
    print("0️⃣  - Voltar")
    print("="*50)


def exibir_menu_festivais():
    """Exibe o menu de festivais"""
    print("\n" + "="*50)
    print("🏆 FESTIVAIS DE CINEMA")
    print("="*50)
    print("1️⃣  - Oscar")
    print("2️⃣  - Globo de Ouro")
    print("3️⃣  - Festival de Cannes")
    print("0️⃣  - Voltar")
    print("="*50)


def exibir_generos(generos_dict):
    """
    Exibe a lista de gêneros disponíveis.
    
    Args:
        generos_dict (dict): Dicionário com nomes e IDs dos gêneros
    """
    print("\n" + "="*40)
    print("🎭 GÊNEROS DISPONÍVEIS")
    print("="*40)
    
    lista_generos = list(generos_dict.keys())
    for i, genero in enumerate(lista_generos, 1):
        print(f"{i:2d}. {genero.capitalize()}")
    
    print("="*40)
    return lista_generos


def validar_opcao_numerica(prompt, minimo=0, maximo=None):
    """
    Valida entrada numérica do usuário.
    
    Args:
        prompt (str): Mensagem a exibir
        minimo (int): Valor mínimo aceito
        maximo (int, optional): Valor máximo aceito
    
    Returns:
        int or None: Número validado ou None se inválido
    """
    try:
        valor = int(input(prompt))
        if maximo is not None:
            if minimo <= valor <= maximo:
                return valor
        elif valor >= minimo:
            return valor
        print(f"⚠️  Por favor, digite um número entre {minimo} e {maximo or '∞'}.")
        return None
    except ValueError:
        print("⚠️  Entrada inválida. Digite um número.")
        return None


def formatar_duracao(minutos):
    """
    Formata duração em minutos para formato legível.
    
    Args:
        minutos (int): Duração em minutos
    
    Returns:
        str: Duração formatada (ex: "2h 30min")
    """
    if not minutos:
        return "N/A"
    
    horas = minutos // 60
    mins = minutos % 60
    
    if horas > 0:
        return f"{horas}h {mins}min"
    return f"{mins}min"