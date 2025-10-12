import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.metrics import mean_squared_error, r2_score
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# Configuração da página
st.set_page_config(
    page_title="Machine Learning Interativo",
    page_icon="",
    layout="wide"
)

# Configuração do estilo dos gráficos
plt.style.use('seaborn-v0_8')  # usando o nome correto do estilo
sns.set_theme()  # configuração moderna do seaborn

def load_data():
    """Função para carregar e fazer o preview inicial dos dados"""
    st.title("🤖 Análise Preditiva Interativa")
    st.markdown("### 1. Carregamento e Visualização dos Dados")

    uploaded_file = st.file_uploader("Escolha o arquivo CSV", type="csv")
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("✅ Arquivo carregado com sucesso!")
        st.markdown("### Preview dos dados")
        st.dataframe(df.head(), use_container_width=True)
        return df
    return None

def select_features_target(df):
    """Função para selecionar features e target"""
    st.markdown("### 2. Seleção de Features e Target")

    # Seleção da variável target
    target = st.selectbox(
        "Selecione a coluna alvo (target):",
        df.columns.tolist()
    )

    # Identificar features
    features = [col for col in df.columns if col != target]

    # Separar X e y
    X = df[features]
    y = df[target]

    # Identificar tipo de problema
    is_regression = y.dtype in ['int64', 'float64'] and len(y.unique()) > 10

    st.info(f"Tipo de problema identificado: {'Regressão' if is_regression else 'Classificação'}")

    return X, y, features, target, is_regression

def split_data(X, y):
    """Função para dividir os dados em treino e teste"""
    st.markdown("### 3. Divisão Treino/Teste")

    test_size = st.slider(
        "Selecione a proporção de dados para teste:",
        min_value=0.1,
        max_value=0.5,
        value=0.2,
        step=0.05
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )

    st.info(f"""
        ✨ Dados divididos com sucesso:
        - Amostras de treino: {X_train.shape[0]}
        - Amostras de teste: {X_test.shape[0]}
    """)

    return X_train, X_test, y_train, y_test

def preprocess_data(X):
    """Função para identificar colunas categóricas e numéricas"""
    cat_cols = X.select_dtypes(include=['object']).columns
    num_cols = X.select_dtypes(include=['int64', 'float64']).columns

    st.markdown("### 4. Pré-processamento dos Dados")
    st.info(f"""
        📊 Informações do pré-processamento:
        - Features numéricas: {len(num_cols)}
        - Features categóricas: {len(cat_cols)}
    """)

    return cat_cols, num_cols

def train_model(X_train, y_train, cat_cols, num_cols, is_regression):
    """Função para treinar o modelo usando Pipeline"""
    st.markdown("### 5. Treinamento do Modelo")

    # Sidebar para parâmetros do modelo
    st.sidebar.header("Parâmetros do Modelo")
    n_estimators = st.sidebar.slider("Número de árvores:", 50, 300, 200, 10)
    max_depth = st.sidebar.slider("Profundidade máxima:", 3, 20, 10)

    # Criar preprocessador
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_cols),
            ('num', 'passthrough', num_cols)
        ]
    )

    # Selecionar modelo apropriado
    if is_regression:
        model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        )
    else:
        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        )

    # Criar e treinar pipeline
    pipeline = Pipeline(steps=[
        ('preprocess', preprocessor),
        ('model', model)
    ])

    # Treinar pipeline
    with st.spinner('Treinando o modelo...'):
        pipeline.fit(X_train, y_train)
    st.success("✅ Pipeline treinado com sucesso!")

    return pipeline

def evaluate_model(model, X_test, y_test, is_regression):
    """Função para avaliar o modelo"""
    st.markdown("### 6. Avaliação do Modelo")

    # Fazer predições
    y_pred = model.predict(X_test)

    if is_regression:
        # Métricas para regressão
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, y_pred)

        st.write("Métricas de Regressão:")
        col1, col2, col3 = st.columns(3)
        col1.metric("MSE", f"{mse:.4f}")
        col2.metric("RMSE", f"{rmse:.4f}")
        col3.metric("R²", f"{r2:.4f}")

    else:
        # Métricas para classificação
        accuracy = accuracy_score(y_test, y_pred)

        st.write("Métricas de Classificação:")
        st.metric("Acurácia", f"{accuracy:.4f}")

        # Relatório de classificação
        st.write("Relatório de Classificação:")
        report = classification_report(y_test, y_pred)
        st.text(report)

        # Matriz de confusão usando Plotly
        st.write("Matriz de Confusão:")
        cm = confusion_matrix(y_test, y_pred)

        # Obter classes únicas em ordem
        classes = np.unique(np.concatenate([y_test, y_pred]))

        # Criar DataFrame para melhor visualização
        cm_df = pd.DataFrame(
            cm,
            index=[f"Real: {str(c)}" for c in classes],
            columns=[f"Pred: {str(c)}" for c in classes]
        )

        # Criar mapa de calor com Plotly
        fig = px.imshow(
            cm_df,
            color_continuous_scale="Blues",
            aspect="auto"
        )

        # Adicionar anotações com os valores
        annotations = []
        for i in range(len(classes)):
            for j in range(len(classes)):
                annotations.append(
                    dict(
                        x=j,
                        y=i,
                        text=str(cm[i, j]),
                        showarrow=False,
                        font=dict(color="black", size=14)
                    )
                )

        # Atualizar layout com as anotações e configurações
        fig.update_layout(
            title="Matriz de Confusão",
            xaxis_title="Previsto",
            yaxis_title="Real",
            xaxis=dict(
                tickmode='array',
                ticktext=[str(c) for c in classes],
                tickvals=list(range(len(classes)))
            ),
            yaxis=dict(
                tickmode='array',
                ticktext=[str(c) for c in classes],
                tickvals=list(range(len(classes)))
            ),
            width=600,
            height=600,
            annotations=annotations
        )

        st.plotly_chart(fig, use_container_width=True)

def plot_feature_importance(pipeline, X):
    """Função para plotar importância das features"""
    st.markdown("### 7. Importância das Features")

    # Obter o modelo do pipeline
    model = pipeline.named_steps['model']
    preprocessor = pipeline.named_steps['preprocess']

    # Obter features numéricas e categóricas
    numeric_features = X.select_dtypes(include=['int64', 'float64']).columns
    categorical_features = X.select_dtypes(include=['object']).columns

    # Lista para armazenar todos os nomes de features
    feature_names = []

    # Adicionar nomes das features categóricas após one-hot encoding
    if len(categorical_features) > 0:
        encoder = preprocessor.named_transformers_['cat']
        for feature, categories in zip(categorical_features, encoder.categories_):
            for category in categories:
                feature_names.append(f"{feature}_{category}")

    # Adicionar nomes das features numéricas
    feature_names.extend(numeric_features)

    # Verificar se o número de features corresponde
    if len(feature_names) != len(model.feature_importances_):
        st.error(f"""
            Erro: Número de features não corresponde à importância do modelo.
            - Features encontradas: {len(feature_names)}
            - Importâncias do modelo: {len(model.feature_importances_)}
            
            Features numéricas: {len(numeric_features)}
            Features categóricas: {len(categorical_features)}
            Total de categorias: {sum(len(cats) for cats in preprocessor.named_transformers_['cat'].categories_)}
        """)
        return

    # Criar DataFrame com as importâncias
    feature_imp = pd.DataFrame({
        'feature': feature_names,
        'importance': model.feature_importances_
    })

    # Ordenar e pegar top 20
    feature_imp = feature_imp.sort_values('importance', ascending=False).head(20)

    # Criar gráfico com plotly
    fig = px.bar(
        feature_imp,
        x='importance',
        y='feature',
        orientation='h',
        title='20 Features Mais Importantes'
    )
    fig.update_layout(height=600)

    st.plotly_chart(fig, use_container_width=True)

def sample_data(df):
    """Função para amostragem de dados"""
    st.markdown("### 8. Amostragem de Dados")

    n_samples = st.slider(
        "Número de amostras aleatórias:",
        min_value=1,
        max_value=len(df),
        value=min(5, len(df))
    )

    if st.button("Gerar Amostras"):
        samples = df.sample(n=n_samples)
        st.dataframe(samples, use_container_width=True)

        # Botão para download
        st.download_button(
            label="💾 Salvar Amostras em CSV",
            data=samples.to_csv(index=False).encode('utf-8'),
            file_name="amostra_questionario.csv",
            mime="text/csv"
        )

def main():
    # Carregar dados
    df = load_data()

    if df is not None:
        # Remover a coluna 'id' se existir
        if 'id' in df.columns:
            df = df.drop('id', axis=1)

        # Selecionar features e target
        X, y, features, target, is_regression = select_features_target(df)

        # Dividir dados
        X_train, X_test, y_train, y_test = split_data(X, y)

        # Identificar colunas categóricas e numéricas
        cat_cols, num_cols = preprocess_data(X)

        # Treinar modelo com pipeline
        pipeline = train_model(X_train, y_train, cat_cols, num_cols, is_regression)

        # Avaliar modelo
        evaluate_model(pipeline, X_test, y_test, is_regression)

        # Plotar importância das features
        plot_feature_importance(pipeline, X)

        # Amostragem de dados
        sample_data(df)

if __name__ == "__main__":
    main()
