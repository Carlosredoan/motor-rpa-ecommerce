# 🛒 Motor RPA - Scraper de E-commerce (LatAm Leader)

Um robô de extração de dados (Web Scraping) dinâmico e resiliente, construído em Python. Este motor foi desenvolvido para navegar no **maior e-commerce da América Latina**, contornar sistemas de segurança Anti-Bot e extrair dados de produtos (títulos e preços reais) de forma limpa e estruturada para análise.

## 🚀 Principais Funcionalidades

Este não é um scraper tradicional que quebra na primeira atualização de HTML do site. Ele utiliza técnicas avançadas de Engenharia de Dados:

* **Evasão de Segurança (Stealth):** Utiliza `undetected-chromedriver` para mascarar a automação e passar indetetável pelos radares de segurança (Cloudflare/Anti-Bots) da plataforma.
* **Simulação de Comportamento Humano:** O robô realiza rolagens de ecrã (scroll) aleatórias e pausas estratégicas entre as páginas, imitando a leitura de um utilizador real para evitar bloqueios de IP (IP Ban).
* **Inteligência Heurística de Extração:** Em vez de depender de classes CSS frágeis (que mudam frequentemente), o motor analisa o texto bruto renderizado e utiliza padrões lógicos para encontrar títulos e preços.
* **Filtro Matemático Anti-Clones:** Bloqueia produtos duplicados injetados maliciosamente pelo código fonte da página e ignora falsos positivos como etiquetas de "Oferta Imperdível" ou "Disponível em X cores".
* **Inteligência de Mercado (Filtro Estatístico):** O motor utiliza a biblioteca Pandas para calcular o preço central (Mediana) do mercado em tempo real, estabelecendo um "piso de realidade" (ex: 40% da mediana) para eliminar automaticamente itens lixo, acessórios ou falsos positivos.
* **Saída Dupla de Dados:** Em vez de uma única lista, o sistema exporta duas planilhas Excel `.xlsx` distintas: um arquivo `BRUTO` com todos os dados para auditoria, e um arquivo `OURO` focado apenas nas oportunidades reais de compra.
* **Pesquisa Dinâmica e Paginação:** O utilizador define o produto alvo e o limite de páginas via terminal. O robô navega sozinho pelas páginas clicando no botão "Seguinte".

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Selenium WebDriver** (Automação de navegador)
* **Undetected-Chromedriver** (Bypass de segurança)
* **Pandas** (Estruturação de dados, estatística e exportação)
* **Openpyxl** (Suporte para ficheiros .xlsx)

## ⚙️ Como Executar

1. Clone este repositório para a sua máquina local.
2. Crie e ative um ambiente virtual:
    python -m venv venv

3. Instale as dependências necessárias:
    pip install undetected-chromedriver selenium pandas openpyxl

4. Execute o motor:
    python robo_extracao.py

5. Introduza o nome do produto que deseja procurar e o limite de páginas quando solicitado no terminal. O motor irá gerar os ficheiros de saída (BRUTO e OURO) na raiz do projeto.

---
*Projeto desenvolvido com foco em resiliência de dados e automação de processos (RPA).*