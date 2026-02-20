from django.shortcuts import render

# O nosso "Dicionário de Ciladas" PT-BR
DICIONARIO_RISCOS = {
    'documentacao_leilao': {
        'peso': 40,
        'termos': ['leilão', 'leilao', 'sinistro', 'recuperado', 'remarcado', 'média monta', 'media monta', 'perda total', 'dublê', 'busca e apreensão', 'np']
    },
    'estrutura_grave': {
        'peso': 50, # Peso altíssimo, foge que é batida forte!
        'termos': ['coluna torta', 'longarina', 'chassi soldado', 'chassi enferrujado', 'estrutura abalada', 'batida forte', 'frente refeita', 'teto trocado']
    },
    'mecanica_grave': {
        'peso': 30,
        'termos': ['fumando', 'fumaça', 'baixando óleo', 'câmbio patinando', 'tranco no câmbio', 'batendo tucho', 'motor rajando', 'junta queimada', 'fervendo', 'misturando água', 'powershift']
    },
    'mecanica_suspeita': {
        'peso': 20,
        'termos': ['coisinha no motor', 'barulho estranho', 'tec tec', 'batendo suspensão', 'barulhinho', 'vazamento crônico', 'isolado']
    },
    'manutencao_pendente': {
        'peso': 15,
        'termos': ['precisa de reparo', 'apenas detalhes', 'fácil de arrumar', 'barato pra fazer', 'assumir dívida', 'doc atrasado', 'multas', 'só pra rodar', 'ar não gela']
    },
    'desgaste_pneus': {
        'peso': 10, # Peso menor, mas serve de alerta para gasto imediato
        'termos': ['pneu careca', 'pneu liso', 'pneus fracos', 'precisa de pneu', 'pneu riscados', 'pneu remold']
    }
}

def analisar_anuncio(texto):
    texto_limpo = texto.lower()
    alertas_encontrados = []
    score_risco = 0
    
    # Varredura do texto
    for categoria, dados in DICIONARIO_RISCOS.items():
        for termo in dados['termos']:
            if termo in texto_limpo:
                alertas_encontrados.append(termo.upper())
                score_risco += dados['peso']
    
    # Limitar o score a 100%
    score_risco = min(100, score_risco)
    
    # Definir o veredito
    if score_risco >= 70:
        veredito = "CILADA MÁXIMA! Foge que é bomba."
        cor = "danger" # Classe CSS vermelha
    elif score_risco >= 30:
        veredito = "ATENÇÃO! Carro exige inspeção mecânica rigorosa."
        cor = "warning" # Classe CSS amarela
    elif score_risco > 0:
        veredito = "Risco Baixo. Fique atento aos detalhes mencionados."
        cor = "info" # Classe CSS azul
    else:
        veredito = "Anúncio Limpo! Nenhum sinal de alerta detectado no texto."
        cor = "success" # Classe CSS verde
        
    return score_risco, alertas_encontrados, veredito, cor

def home(request):
    contexto = {}
    
    if request.method == 'POST':
        texto_anuncio = request.POST.get('anuncio_texto', '')
        
        if texto_anuncio:
            score, alertas, veredito, cor = analisar_anuncio(texto_anuncio)
            contexto = {
                'texto_original': texto_anuncio,
                'score': score,
                'alertas': alertas,
                'veredito': veredito,
                'cor': cor,
                'analisado': True
            }
            
    return render(request, 'index.html', contexto)