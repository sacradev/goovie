# main.py
"""
Roleta de Filmes Dinâmica - Menu Principal
Aplicação para descobrir e sortear filmes com filtros avançados
"""

import random
from config import VERSION, GENEROS
from utils import *
from api_tmdb import *
from scraper_festivals import get_festival_winners


def menu_filmes_populares():
    """Submenu de filmes populares"""
    while True:
        print("\n" + "="*50)
        print("🔥 FILMES POPULARES")
        print("="*50)
        print("1️⃣  - Ver Top 10")
        print("2️⃣  - Ver Top 20")
        print("3️⃣  - Sortear um filme aleatório")
        print("0️⃣  - Voltar")
        print("="*50)
        
        escolha = input("\n➤ Escolha: ").strip()
        
        if escolha == '0':
            break
        
        filmes = buscar_filmes_populares()
        
        if not filmes:
            print("❌ Não foi possível buscar filmes. Verifique sua conexão.")
            pausar()
            continue
        
        if escolha == '1':
            exibir_lista_de_filmes(filmes, limite=10, titulo_lista="Top 10 Filmes Populares")
        elif escolha == '2':
            exibir_lista_de_filmes(filmes, limite=20, titulo_lista="Top 20 Filmes Populares")
        elif escolha == '3':
            filme = random.choice(filmes)
            exibir_filme_sorteado(filme)
        else:
            print("❌ Opção inválida.")
        
        pausar()


def menu_filtro_genero():
    """Submenu de filtro por gênero"""
    lista_generos = exibir_generos(GENEROS)
    
    escolha = validar_opcao_numerica("\n➤ Escolha o gênero (0 para voltar): ", 0, len(lista_generos))
    
    if escolha == 0 or escolha is None:
        return
    
    genero_escolhido = lista_generos[escolha - 1]
    genero_id = GENEROS[genero_escolhido]
    
    print(f"\n✅ Gênero selecionado: {genero_escolhido.capitalize()}")
    
    # Submenu de filtros adicionais
    while True:
        print("\n" + "="*50)
        print("🎯 FILTROS ADICIONAIS")
        print("="*50)
        print("1️⃣  - Por década")
        print("2️⃣  - Por ano específico")
        print("3️⃣  - Sortear aleatório (melhores avaliados)")
        print("0️⃣  - Voltar")
        print("="*50)
        
        escolha_filtro = input("\n➤ Escolha: ").strip()
        
        if escolha_filtro == '0':
            break
        
        if escolha_filtro == '1':
            # Por década
            print("\n📅 DÉCADAS DISPONÍVEIS:")
            decadas = [(1910 + i*10, 1919 + i*10) for i in range(11)]
            decadas.append((2020, 2029))
            
            for i, (inicio, fim) in enumerate(decadas, 1):
                print(f"{i:2d}. {inicio}s ({inicio}-{fim})")
            
            dec_escolha = validar_opcao_numerica("\n➤ Escolha a década: ", 1, len(decadas))
            
            if dec_escolha:
                inicio, fim = decadas[dec_escolha - 1]
                filmes = buscar_filmes_por_genero(genero_id, inicio, fim)
                
                if filmes:
                    exibir_lista_de_filmes(filmes[:20], titulo_lista=f"Top 20 - {genero_escolhido.capitalize()} ({inicio}s)")
                else:
                    print("❌ Nenhum filme encontrado para esta década.")
                pausar()
        
        elif escolha_filtro == '2':
            # Por ano
            ano = validar_opcao_numerica("➤ Digite o ano (ex: 2020): ", 1900, 2030)
            
            if ano:
                filmes = buscar_filmes_por_genero(genero_id, ano, ano)
                
                if filmes:
                    exibir_lista_de_filmes(filmes[:20], titulo_lista=f"Top 20 - {genero_escolhido.capitalize()} ({ano})")
                else:
                    print(f"❌ Nenhum filme encontrado para {ano}.")
                pausar()
        
        elif escolha_filtro == '3':
            # Sortear aleatório
            filmes = buscar_filmes_por_genero(genero_id)
            
            if filmes:
                filme = random.choice(filmes[:20])
                exibir_filme_sorteado(filme)
            else:
                print("❌ Nenhum filme encontrado.")
            pausar()


def menu_filtro_ator():
    """Submenu de filtro por ator"""
    nome = input("\n➤ Digite o nome do ator/atriz: ").strip()
    
    if not nome:
        return
    
    id_ator = buscar_pessoa(nome)
    
    if not id_ator:
        pausar()
        return
    
    print("\n" + "="*50)
    print("📊 OPÇÕES DE VISUALIZAÇÃO")
    print("="*50)
    print("1️⃣  - Top 5 filmes")
    print("2️⃣  - Top 10 filmes")
    print("3️⃣  - Top 20 filmes")
    print("4️⃣  - Top 100 filmes")
    print("5️⃣  - Top 500 (com filtro de qualidade)")
    print("="*50)
    
    escolha = input("\n➤ Escolha: ").strip()
    
    limites = {'1': 5, '2': 10, '3': 20, '4': 100, '5': 500}
    limpar = (escolha == '5')
    
    if escolha in limites:
        filmes = buscar_filmes_por_ator(id_ator, limpar_superastros=limpar)
        
        if filmes:
            exibir_lista_de_filmes(filmes[:limites[escolha]], titulo_lista=f"Filmografia - {nome}")
        else:
            print("❌ Nenhum filme encontrado.")
    
    pausar()


def menu_filtro_diretor():
    """Submenu de filtro por diretor"""
    nome = input("\n➤ Digite o nome do diretor: ").strip()
    
    if not nome:
        return
    
    id_diretor = buscar_pessoa(nome)
    
    if not id_diretor:
        pausar()
        return
    
    print("\n" + "="*50)
    print("📊 OPÇÕES DE VISUALIZAÇÃO")
    print("="*50)
    print("1️⃣  - Top 5 filmes")
    print("2️⃣  - Top 10 filmes")
    print("3️⃣  - Top 20 filmes")
    print("4️⃣  - Top 100 filmes")
    print("5️⃣  - Top 500 (com filtro de qualidade)")
    print("="*50)
    
    escolha = input("\n➤ Escolha: ").strip()
    
    limites = {'1': 5, '2': 10, '3': 20, '4': 100, '5': 500}
    limpar = (escolha == '5')
    
    if escolha in limites:
        filmes = buscar_filmes_por_diretor(id_diretor, limpar_superastros=limpar)
        
        if filmes:
            exibir_lista_de_filmes(filmes[:limites[escolha]], titulo_lista=f"Filmografia - {nome}")
        else:
            print("❌ Nenhum filme encontrado.")
    
    pausar()


def menu_filtro_duracao():
    """Submenu de filtro por duração"""
    print("\n⏱️  FILTRO POR DURAÇÃO")
    
    min_duracao = validar_opcao_numerica("➤ Duração mínima (minutos): ", 1, 500)
    max_duracao = validar_opcao_numerica("➤ Duração máxima (minutos): ", 1, 500)
    
    if min_duracao and max_duracao and min_duracao <= max_duracao:
        filmes = buscar_filmes_por_duracao(min_duracao, max_duracao)
        
        if filmes:
            exibir_lista_de_filmes(filmes[:20], titulo_lista=f"Filmes de {min_duracao}-{max_duracao} min")
        else:
            print("❌ Nenhum filme encontrado nessa faixa de duração.")
    else:
        print("❌ Valores inválidos.")
    
    pausar()


def menu_filtros():
    """Menu principal de filtros"""
    while True:
        exibir_menu_filtros()
        
        escolha = input("\n➤ Escolha: ").strip()
        
        if escolha == '0':
            break
        elif escolha == '1':
            menu_filtro_genero()
        elif escolha == '2':
            menu_filtro_ator()
        elif escolha == '3':
            menu_filtro_diretor()
        elif escolha == '4':
            menu_filtro_duracao()
        else:
            print("❌ Opção inválida.")
            pausar()


def menu_festivais():
    """Menu de festivais (BETA)"""
    while True:
        exibir_menu_festivais()
        
        escolha = input("\n➤ Escolha: ").strip()
        
        if escolha == '0':
            break
        
        ano = validar_opcao_numerica("➤ Digite o ano do festival: ", 1920, 2024)
        
        if not ano:
            continue
        
        festival_map = {'1': 'oscar', '2': 'golden_globe', '3': 'cannes'}
        festival_nome = {'1': 'Oscar', '2': 'Globo de Ouro', '3': 'Cannes'}
        
        if escolha in festival_map:
            winners = get_festival_winners(festival_map[escolha], ano)
            exibir_vencedores_festival(festival_nome[escolha], ano, winners)
        
        pausar()


def menu_estreias():
    """Menu de estreias"""
    while True:
        print("\n" + "="*50)
        print("🎞️  PRÓXIMAS ESTREIAS")
        print("="*50)
        print("1️⃣  - Estreias do mês")
        print("2️⃣  - Estreias até o fim do ano")
        print("0️⃣  - Voltar")
        print("="*50)
        
        escolha = input("\n➤ Escolha: ").strip()
        
        if escolha == '0':
            break
        
        if escolha == '1':
            filmes = buscar_estreias('mes')
            if filmes:
                exibir_lista_de_filmes(filmes, titulo_lista="Estreias do Mês")
            else:
                print("❌ Nenhuma estreia encontrada para este mês.")
        
        elif escolha == '2':
            filmes = buscar_estreias('ano')
            if filmes:
                exibir_lista_de_filmes(filmes, titulo_lista="Estreias até o Fim do Ano")
            else:
                print("❌ Nenhuma estreia encontrada.")
        
        pausar()


def main():
    """Função principal"""
    print("\n🎬 Bem-vindo à Roleta de Filmes!")
    
    while True:
        exibir_menu_principal(VERSION)
        
        escolha = input("\n➤ Escolha uma opção: ").strip()
        
        if escolha == '0':
            print("\n👋 Obrigado por usar a Roleta de Filmes! Até logo!\n")
            break
        elif escolha == '1':
            menu_filmes_populares()
        elif escolha == '2':
            menu_filtros()
        elif escolha == '3':
            print("\n⚠️  ATENÇÃO: Funcionalidade em BETA (web scraping instável)\n")
            menu_festivais()
        elif escolha == '4':
            menu_estreias()
        else:
            print("\n❌ Opção inválida. Tente novamente.")
            pausar()


if __name__ == "__main__":
    main()