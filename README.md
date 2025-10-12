# Análise de Estresse em Estudantes - Projeto Integrador

## 📋 Descrição do Projeto
Este projeto consiste em uma aplicação web interativa desenvolvida com Streamlit para análise e predição de estresse em estudantes, utilizando técnicas de Machine Learning. O sistema processa dados de um questionário aplicado a estudantes e utiliza Random Forest para prever níveis de melhora no estresse.

## 🛠️ Tecnologias Utilizadas
- Python 3.x
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Matplotlib
- Seaborn

## 📊 Funcionalidades Principais

### 1. Carregamento e Visualização de Dados
- Upload do arquivo CSV com dados do questionário
- Visualização prévia dos dados carregados
- Seleção interativa de amostras aleatórias

### 2. Pré-processamento
- One-Hot Encoding automático para variáveis categóricas
- Tratamento de dados numéricos
- Divisão automática entre dados de treino e teste

### 3. Modelagem
- Treinamento de Random Forest Classifier
- Configuração interativa de hiperparâmetros
- Avaliação do modelo com métricas de classificação

### 4. Visualizações
- Matriz de confusão interativa
- Gráfico das features mais importantes
- Relatório detalhado de classificação

## 📁 Estrutura do Projeto
```
├── app.py                         # Aplicação principal Streamlit
├── criarDados.py                  # Script para geração de dados
├── questionario_estudantes.csv    # Dataset principal
├── treinamentoDeModelo.ipynb      # Notebook com desenvolvimento do modelo
└── README.md                      # Documentação do projeto
```

## 🚀 Como Executar

1. Clone o repositório:
```bash
git clone [URL_DO_REPOSITÓRIO]
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute a aplicação:
```bash
streamlit run app.py
```

## 📈 Funcionalidades do Modelo

### Pré-processamento
- Identificação automática de colunas categóricas e numéricas
- Aplicação de One-Hot Encoding para variáveis categóricas
- Preservação de variáveis numéricas

### Modelo de Machine Learning
- Random Forest Classifier
- Parâmetros configuráveis:
  - n_estimators
  - max_depth
  - random_state

### Métricas de Avaliação
- Acurácia
- Matriz de confusão
- Relatório de classificação detalhado
- Análise de importância das features

## 🎯 Resultados
O modelo é capaz de prever a melhora no nível de estresse dos estudantes com base nas características fornecidas no questionário. As visualizações interativas permitem uma análise detalhada dos resultados e das features mais relevantes para a predição.

## 📊 Visualizações Disponíveis
1. Preview dos dados carregados
2. Matriz de confusão interativa
3. Gráfico de importância das features
4. Métricas de performance do modelo
5. Amostras aleatórias do dataset

## 👥 Interatividade com Usuário
- Seleção da coluna alvo
- Ajuste da proporção treino/teste
- Configuração de parâmetros do modelo
- Seleção de amostras aleatórias
- Download de dados processados

## 🔄 Fluxo de Processamento
1. Carregamento dos dados
2. Pré-processamento
3. Treinamento do modelo
4. Avaliação
5. Visualização dos resultados

## ⚠️ Requisitos do Sistema
- Python 3.x
- Memória RAM suficiente para processamento dos dados
- Conexão com internet para carregamento de dependências

## 🤝 Como Contribuir
1. Faça um Fork do projeto
2. Crie uma Branch para sua Feature
3. Adicione suas mudanças
4. Commit suas mudanças
5. Push a Branch
6. Abra um Pull Request

## 📝 Notas
- O sistema está otimizado para datasets com estrutura similar ao questionário de estudantes
- Recomenda-se revisar os parâmetros do modelo para diferentes conjuntos de dados
- As visualizações são interativas e podem ser exportadas

## 📫 Contato
Para questões e sugestões, por favor abra uma issue no repositório do projeto.
