import pandas as pd
import numpy as np
import random

# ---------- Definir listas de opções ----------
generos = ["Mulher Cis", "Mulher Trans", "Homem Cis", "Homem Trans"]
eixos = ["Licenciatura", "Computação", "Negócios e Produção"]
modelos_trabalho = ["Presencial", "Híbrido", "Remoto", "Não trabalho"]
carac_trabalho = ["Calmo","Organizado","Silencioso","Relaxante","Agitado","Caótico",
                  "Barulhento","Estressante","Monótono","Flexível","Inovador","Produtivo",
                  "Colaborativo","Dinâmico","Desafiador","Estável","Tóxico","Sobrecarregante",
                  "Imprevisível","Hierarquizado rigidamente","Instável"]
carac_casa = ["Confortável","Organizado","Tranquilo","Harmonioso","Seguro","Aconchegante",
              "Silencioso","Acolhedor","Desorganizado","Barulhento","Desconfortável",
              "Caótico","Desgastante","Cansativo","Opressivo","Inseguro"]
palavras_provas = ["Ansioso", "Cansado", "Motivado", "Estressado", "Confiante", "Exausto"]
habitos = ["Exercícios Físicos","Boa alimentação","Passear ao Ar Livre","Sair com amigos",
           "Boa rotina de sono","Hidratação","Ler","Meditação","Ouvir música",
           "Tempo com a família","Serviço de apoio à saúde mental","Não se aplica"]
vicios = ["Comparação social","Autocobrança","Sair com frequência","Fumar/Vaping",
          "Consumo de álcool","Isolamento","Hábitos alimentares disfuncionais",
          "Trocar dia por noite","Dependência de alarmes múltiplos","Vício em estudo","Não se aplica"]
dificuldades_grupo = ["Falta de comunicação","Prazos diferentes","Desorganização",
                      "Desigualdade de esforço","Dificuldade de consenso","Pouca colaboração"]

# ---------- Gerar 100 respostas ----------
data = []
for i in range(1, 101):
    data.append({
        "id": i,
        "genero": random.choice(generos),
        "eixo": random.choice(eixos),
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
        "habitos": ", ".join(random.sample(habitos, k=random.randint(2,3))),
        "habitos_ajuda": random.randint(1,5),
        "vicios": ", ".join(random.sample(vicios, k=random.randint(2,3))),
        "vicios_contribuicao": random.randint(1,5),
        "acompanhamento_psico": random.choice(["Sim","Não"]),
        "tipo_servico": random.choice(["Público","Privado","Não se aplica","Outro"]),
        "melhora_estresse": random.choice(["Sim","Não","Não se aplica"])
    })

# ---------- Criar DataFrame ----------
df = pd.DataFrame(data)

# ---------- Salvar em CSV ----------
df.to_csv("questionario_estudantes.csv", index=False, encoding="utf-8")

print(df.head())
