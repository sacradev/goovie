# 🎬 GOOVIE - Roleta de Filmes Inteligente

 **GOO**d mo**VIE** - Seu agregador e buscador de filmes com filtros avançados

## 🎯 Sobre

GOOVIE é uma aplicação Python que te ajuda a descobrir filmes incríveis usando a API do TMDB. 
Cansou de procurar em várias listas? Deixa o GOOVIE fazer isso por você!

## ✨ Funcionalidades

- 🔥 **Filmes Populares**: Top 10/20 e sorteio aleatório
- 🎭 **Filtros Avançados**: 
  - Por gênero (13 categorias)
  - Por ator/atriz
  - Por diretor
  - Por duração
  - Por ano/década
- 🏆 **Festivais** (BETA): Oscar, Globo de Ouro, Cannes
- 📅 **Estreias**: Próximas do mês e do ano

## 🚀 Como Usar

### Pré-requisitos
- Python 3.8 ou superior
- Conta gratuita no TMDB

### Instalação

1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/goovie.git
cd goovie
```
2. Instale as dependências
```bash
pip install -r requirements.txt
```
3. Configure sua API Key

- Copie o arquivo .env.example para .env
- Crie uma conta em https://www.themoviedb.org/settings/api
- Adicione sua chave no arquivo .env

4. Execute
```
python main.py
```
🛠️ Tecnologias
- Python 3.13
- Requests (API REST)
- BeautifulSoup4 (Web Scraping)
- TMDB API


📂 Estrutura do Projeto
```

goovie/
├── main.py              # Menu principal
├── api_tmdb.py          # Integração com TMDB
├── scraper_festivals.py # Web scraping festivais
├── utils.py             # Funções auxiliares
├── config.py            # Configurações
├── .env                 # Credenciais (não commitar!)
└── requirements.txt     # Dependências
```
🎓 História do Projeto
Criado por necessidade (e preguiça 😅) de procurar vencedores de festivais em várias listas. Por que não criar MEU próprio agregador?

GOOVIE = GOOd moVIE

Este foi meu primeiro projeto consumindo API externa, desenvolvido durante o curso técnico de Desenvolvimento de Sistemas no SENAI.

Principais desafios superados:

- Organizar código de 900 linhas em módulos
- Proteger credenciais com variáveis de ambiente
- Lidar com limitações de APIs de terceiros
- Web scraping de páginas dinâmicas

⚠️ Limitações Conhecidas
- API TMDB: Ocasionalmente retorna programas de TV misturados com filmes
- Web Scraping: Festivais em BETA (estrutura da Wikipedia pode mudar)
- Idiomas: Alguns títulos originais podem aparecer em caracteres não-latinos

🔮 Melhorias Futuras
- Filtro adicional para remover conteúdo não-filme
- Cache local para reduzir chamadas à API
- Interface gráfica (GUI)
- Deploy web (Flask)
- Testes automatizados

📝 Licença 
- MIT

👤 Autor

- Sacramento - Estudante de Desenvolvimento de Sistemas
Curso Técnico SENAI 2026
- GitHub: @sacradev

Feito com ❤️ e Python 🐍

