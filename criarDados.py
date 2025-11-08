import pandas as pd
import numpy as np
import random

# ---------- Definir listas de opções ----------
generos = ["Mulher Cis", "Mulher Trans", "Homem Cis", "Homem Trans"]
dec_racial=["Preto", "Pardo", "Indigena", "Branco", "Amarelo"]
idade=[]
duracao_semestres=["6 semestres", "8 semestres", "10 semestres"]
eixos = ["Licenciatura", "Computação", "Negócios e Produção"]
seme_atual=[] #avaliar Possivel erro
rotina_trab_VS_estudo= ["1 - Nenhum pouco", "2 - pouco", "3 - regular", "4 - interfere", "5 interfere muito"] #escala de 1 a 5
modelos_trabalho = ["Presencial", "Híbrido", "Remoto", "Não trabalho"]
carac_trabalho = ["Calmo","Organizado","Silencioso","Relaxante","Agitado","Caótico",
                  "Barulhento","Estressante","Monótono","Flexível","Inovador","Produtivo",
                  "Colaborativo","Dinâmico","Desafiador","Estável","Tóxico","Sobrecarregante",
                  "Imprevisível","Hierarquizado rigidamente","Instável", "Não trabalho"]
rotina_casa_VS_estudo= ["1 - Nenhum pouco", "2 - pouco", "3 - regular", "4 - interfere", "5 interfere muito"] #avaliar Possivel erro #escala de 1 a 5
cia_casa=[] #avaliar Possivel erro
pressao_familiar=[] #avaliar Possivel erro
carac_casa = ["Confortável","Organizado","Tranquilo","Harmonioso","Seguro","Aconchegante",
              "Silencioso","Acolhedor","Desorganizado","Barulhento","Desconfortável",
              "Caótico","Desgastante","Cansativo","Opressivo","Inseguro"]
contato_no_presencial= ["1 - discordo plenamente", "2 - discordo", "3 - parcialmente", "4 - concordo", "5 concordo  plenamente"] #avaliar Possivel erro
contoto_online_dificuldade= ["1 - discordo plenamente", "2 - discordo", "3 - parcialmente", "4 - concordo", "5 concordo  plenamente"] #avaliar Possivel erro
stress_provas=["1 - Nenhum pouco", "2 -  Pouco",  "3 - Moderado", "4 - Estressante", "5 - Muito Estressante"] #avaliar Possivel erro
palavras_provas=[] #avaliar Possivel erro
palavras_provas = ["Ansioso", "Cansado", "Motivado", "Estressado", "Confiante", "Exausto"]
ressao_colegas=["1 - Nenhum pouco", "2 -  Pouco", "3 - Moderado", "4 - Estressante", "5 - Muito Estressante"] #avaliar Possivel erro

dificuldades_grupo = ["Falta de comunicação","Prazos diferentes","Desorganização",
                      "Desigualdade de esforço","Dificuldade de consenso","Pouca colaboração"]
enfrentamento_estudante=["Analisar a situação, lidar com a situação com inteligência.",
    "Buscar apoio, com amigos, familiares ou colegas.",
    "Não consegue lidar bem, costuma ter paralisia ou piora do estresse.",
    "Distrações, busca fontes de prazeres ou vícios para relaxar.",
    "Isolamento Temporário, toma tempo para si e processar o stress.",
    "Autocuidado, busca atividades para relaxar a mente.",
    "Cuidado Emocional, permite-se sentir as emoções e depois se recompor."]
habitos = ["Exercícios Físicos","Boa alimentação","Passear ao Ar Livre","Sair com amigos",
           "Boa rotina de sono","Hidratação","Ler","Meditação","Ouvir música",
           "Tempo com a família","Serviço de apoio à saúde mental","Não se aplica"]
habitos_quem_ajuda=["1 - Nenhum pouco", "2 - Pouco", "3 - Moderado", "4 - Ajuda", "5 - Ajuda muito"]

vicios = ["Comparação social","Autocobrança","Sair com frequência","Fumar/Vaping",
          "Consumo de álcool","Isolamento","Hábitos alimentares disfuncionais",
          "Trocar dia por noite","Dependência de alarmes múltiplos","Vício em estudo","Não se aplica"]

conntrib_vicios=["1 - Nenhum pouco", "2 - Pouco", "3 - Moderado", "4 - Contribui(em)", "5 - Contribui muito(em)"] #avaliar Possivel erro
acompanhamento_psico = ["Sim","Não"] #avaliar Possivel  erro

serv_publico= ["Público", "Privado", "Não se aplica", "Outro"] #avaliar Possivel erro 
percepcao_melhora=["Sim","Não","Não se aplica"] #avaliar Possivel erro

# ---------- Gerar 100 respostas ----------
data = []
for i in range(1, 101):
    data.append({
        "id": i,
        "genero": random.choice(generos),
        "declaracao_racial": random.choice(dec_racial),
        "idade": random.randint(1, 100),
        "estagio_academico": random.choice(duracao_semestres),
        "eixo": random.choice(eixos),
        "semestre_atual": random.randint(1,10),
        "rotina_trabalho_estudo": random.choice(rotina_trab_VS_estudo), #avaliar depois
        "duracao_semestres": random.choice([6,8,10]),
        "semestre_atual": random.randint(1,10),
        "interferencia_trabalho": random.randint(1,5),
        "modelo_trabalho": random.choice(modelos_trabalho), 
        "caracteristicas_trabalho": ", ".join(random.sample(carac_trabalho, k=random.randint(2,4))), 
        "interferencia_casa": random.randint(1,5), 
        "mora_so": random.choice(["Sim","Não"]),
        "pressao_familiar": random.randint(1,5),
        "caracteristicas_casa": ", ".join(random.sample(carac_casa, k=random.randint(2,4))), 
        "ambiente_estudo": random.choice(["Sim","Não","Outro"]), 
        "falta_contato_presencial": random.randint(1,5),
        "dificuldade_online": random.randint(1,5),
        "stress_provas": random.randint(1,5), 
        "palavra_provas": random.choice(palavras_provas), 
        "pressao_colegas": random.randint(1,5),
        "dificuldades_grupo": random.choice(dificuldades_grupo),
        "estrategia_enfrentamento": random.choice(enfrentamento_estudante),
        "habitos": ", ".join(random.sample(habitos, k=random.randint(2,3))),
        "habitos_ajuda": random.randint(1,5),
        "vicios": ", ".join(random.sample(vicios, k=random.randint(2,3))),
        "vicios_contribuicao": random.randint(1,5),
        "acompanhamento_psico": random.choice(["Sim","Não"]), #atual
        "tipo_servico": random.choice(["Público","Privado","Não se aplica","Outro"]),
        "melhora_estresse": random.choice(["Sim","Não","Não se aplica"])
    })

# ---------- Criar DataFrame ----------
df = pd.DataFrame(data)

# ---------- Salvar em CSV ----------
df.to_csv("questionario_estudantes.csv", index=False, encoding="utf-8")

print(df.head())
