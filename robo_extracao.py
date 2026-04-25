import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pandas as pd
import time
import random

def rolagem_humana(driver):
    print("👤 Simulando leitura e rolagem...")
    for _ in range(3):
        passo = random.randint(300, 700)
        driver.execute_script(f"window.scrollBy(0, {passo});")
        time.sleep(random.uniform(1.0, 2.0))

def iniciar_motor_premium():
    print("\n" + "="*55)
    produto_alvo = input("🎯 Produto para minerar (ex: notebook, ps5): ").strip()
    paginas_str = input("📄 Quantas páginas varrer? (Digite um número ou dê Enter para TODAS): ").strip()
    print("="*55 + "\n")
    
    if not produto_alvo:
        print("⚠️ Operação cancelada.")
        return
        
    # --- MODO INFINITO INTELIGENTE ---
    if paginas_str.isdigit():
        limite_paginas = int(paginas_str)
    else:
        print("⚠️ MODO INFINITO ATIVADO. O robô vai varrer até o fim do site!")
        limite_paginas = float('inf')

    termo_busca = produto_alvo.replace(' ', '-')
    url = f"https://lista.mercadolivre.com.br/{termo_busca}"
    nome_arquivo = f"precos_{termo_busca}.xlsx"

    print(f"🚀 Ligando Motor Premium (Alvo: {produto_alvo.upper()})")
    
    options = uc.ChromeOptions()
    options.add_argument('--window-size=1920,1080') 
    
    driver = uc.Chrome(options=options, version_main=147)
    wait = WebDriverWait(driver, 15) 
    
    lista_dados = []
    titulos_vistos = set() # Escudo contra produtos duplicados na mesma varredura
    pagina_atual = 1
    
    try:
        print(f"🛒 Acessando: {url}")
        driver.get(url)
        
        while pagina_atual <= limite_paginas:
            print(f"\n--- 📄 Lendo Página {pagina_atual} ---")
            
            try:
                # Simplificamos o seletor para pegar apenas o item pai e evitar duplicação do DOM
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.ui-search-layout__item')))
            except TimeoutException:
                print("⚠️ O site demorou muito a responder ou não há produtos. Abortando página.")
                break
                
            rolagem_humana(driver)
            
            produtos = driver.find_elements(By.CSS_SELECTOR, '.ui-search-layout__item')
            print(f"📦 Extraindo {len(produtos)} caixas...")
            
            for item in produtos:
                try:
                    texto_bruto = item.get_attribute("innerText")
                    linhas = [linha.strip() for linha in texto_bruto.split('\n') if linha.strip()]
                    
                    titulo = ""
                    preco_texto = ""
                    
                    # 1. Blindagem do Título (Adicionada a palavra 'disponível')
                    palavras_ignoradas = ["oferta imperdível", "mais vendido", "patrocinado", "destaque", "frete grátis", "disponível"]
                    for linha in linhas:
                        linha_lower = linha.lower()
                        # É o título se for longo E não for uma palavra da lista negra
                        if len(linha) > 15 and not any(palavra in linha_lower for palavra in palavras_ignoradas):
                            titulo = linha
                            break
                            
                    # 2. Blindagem do Preço (Capturando Cêntimos Escondidos)
                    for i, linha in enumerate(linhas):
                        if linha == "R$" and i + 1 < len(linhas):
                            preco_texto = linhas[i+1] # Pega os reais (ex: 18)
                            
                            # Verifica se a próxima linha tem os cêntimos (ex: 90)
                            if i + 2 < len(linhas) and linhas[i+2].isdigit() and len(linhas[i+2]) <= 2:
                                preco_texto = f"{preco_texto},{linhas[i+2]}"
                            break
                    
                    # 3. Blindagem contra Duplicados
                    if titulo and preco_texto:
                        if titulo not in titulos_vistos:
                            titulos_vistos.add(titulo) # Regista que este produto já foi lido
                            
                            # Limpa o preço para o Excel aceitar fórmulas
                            preco_limpo = float(preco_texto.replace('.', '').replace(',', '.'))
                            
                            lista_dados.append({
                                'Produto': titulo, 
                                'Preço': preco_limpo 
                            })
                            print(f"✔️ {titulo[:45]}... | R$ {preco_limpo:.2f}")
                        
                except Exception:
                    continue
            
            if pagina_atual < limite_paginas:
                try:
                    print("➡️ Procurando o botão 'Seguinte'...")
                    botao_seguinte = driver.find_element(By.CSS_SELECTOR, '.andes-pagination__button--next a')
                    url_proxima = botao_seguinte.get_attribute('href')
                    
                    if url_proxima:
                        driver.get(url_proxima)
                        pagina_atual += 1
                        
                        pausa = random.uniform(8.0, 15.0)
                        print(f"☕ Pausa estratégica de {pausa:.1f} segundos para despistar o radar...")
                        time.sleep(pausa)
                        
                    else:
                        print("🏁 Fim dos resultados. Não há mais páginas.")
                        break
                except NoSuchElementException:
                    print("🏁 Botão de próxima página não encontrado.")
                    break
            else:
                break 

        if lista_dados:
            df = pd.DataFrame(lista_dados)
            
            # --- INTELIGÊNCIA SÊNIOR DE DADOS ---
            print("\n🧠 Analisando dados estatisticamente...")
            # 1. Achar o preço central do mercado
            mediana_mercado = df['Preço'].median()
            
            # 2. Piso de realidade (Exclui acessórios e lixo - 40% da mediana)
            piso_realidade = mediana_mercado * 0.40 
            
            # 3. Isolar apenas as verdadeiras oportunidades (Acima do piso, abaixo ou igual à mediana)
            oportunidades = df[(df['Preço'] >= piso_realidade) & (df['Preço'] <= mediana_mercado)].copy()
            oportunidades = oportunidades.sort_values(by='Preço', ascending=True)
            
            # 4. Salvar as duas planilhas
            nome_bruto = f"BRUTO_{nome_arquivo}"
            nome_ouro = f"OURO_{nome_arquivo}"
            
            df.to_excel(nome_bruto, index=False)
            oportunidades.to_excel(nome_ouro, index=False)
            
            print(f"\n✅ MINERAÇÃO CONCLUÍDA E DADOS PROCESSADOS!")
            print(f"📊 Resumo do Mercado para '{produto_alvo.upper()}':")
            print(f"   - Produtos Lidos: {len(df)}")
            print(f"   - Preço Central (Mediana): R$ {mediana_mercado:.2f}")
            print(f"   - Piso de Segurança (Anti-Lixo): R$ {piso_realidade:.2f}")
            print(f"   - 🎯 Oportunidades Reais Salvas: {len(oportunidades)}")
            print(f"\n📁 Ficheiros gerados:")
            print(f"   1. {nome_bruto} (Todos os dados extras para auditoria)")
            print(f"   2. {nome_ouro} (Apenas as melhores ofertas filtradas)")
        else:
            print("\n⚠️ Nenhuma extração bem sucedida.")

    finally:
        driver.quit()
        print("🏁 Motores desligados em segurança.\n")

if __name__ == "__main__":
    iniciar_motor_premium()