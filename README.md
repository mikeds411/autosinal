# 🚗 AutoSinal: Detector de Ciladas em Anúncios Automotivos

##  O Problema
O mercado de carros usados no Brasil sofre com a assimetria de informação. Vendedores frequentemente utilizam jargões ou eufemismos (ex: "apenas detalhes", "recuperado", "barulhinho") para mascarar problemas estruturais, mecânicos ou de documentação severos, induzindo compradores leigos a péssimos negócios.

##  A Solução
O **AutoSinal** é uma aplicação web que utiliza Processamento de Linguagem Natural (NLP) baseado em regras para analisar o texto de anúncios de carros usados. A ferramenta extrai entidades e jargões do texto, categoriza o nível de gravidade e calcula um "Score de Risco" (de 0 a 100%), emitindo um alerta claro para o comprador.

##  Tecnologias e Técnicas Utilizadas
* **Linguagem:** Python
* **Web Framework:** Django (Arquitetura MVT)
* **Data Science / NLP:** * Exploração de Dados e Filtragem (Pandas / Jupyter)
  * Feature Engineering (Engenharia de Atributos)
  * Rule-Based NLP (Sistemas Baseados em Regras)
  * Weighted Scoring (Pontuação Ponderada)
* **Front-end:** HTML5, Bootstrap 5

##  Como o Modelo Funciona (Lógica de Negócio)
O sistema não apenas busca palavras, mas as categoriza por peso de impacto no veículo:
1. **Estrutura Grave (Peso 50):** Danos irreversíveis (ex: coluna torta, chassi soldado).
2. **Documentação (Peso 40):** Problemas legais ou de histórico (ex: leilão, sinistro).
3. **Mecânica Grave (Peso 30):** Falhas críticas de motor/câmbio (ex: fumando, powershift).
4. **Desgastes e Manutenção (Peso 10-20):** Alertas de gastos imediatos (ex: pneu careca, doc atrasado).

## 🚀 Como rodar o projeto localmente

1. Clone este repositório:
   `git clone https://github.com/seu-usuario/autosinal.git`
2. Crie e ative um ambiente virtual:
   `python -m venv venv`
   `source venv/bin/activate` (Linux/Mac) ou `venv\Scripts\activate` (Windows)
3. Instale as dependências:
   `pip install django`
4. Rode as migrações e inicie o servidor:
   `python manage.py migrate`
   `python manage.py runserver`
5. Acesse `http://127.0.0.1:8000/` no seu navegador.