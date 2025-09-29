import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = {
    'ID': ['C1', 'C2', 'C3', 'C4', 'E1', 'E2', 'E3', 'E4', 'D1', 'D2', 'D3', 'D4'],
    'Ano': [2017, 2020, 2021, 2022, 2021, 2017, 2016, 2019, 2021, 2022, 2018, 2023],
    'Tema Principal': ['Contínua', 'Contínua', 'Contínua', 'Contínua', 'Experimental', 'Experimental', 'Experimental', 'Experimental', 'Contínua', 'Contínua', 'Contínua', 'Contínua'],
    'Tipo de Estudo': ['Visão/Roadmap', 'Revisão Sistemática', 'Survey', 'Revisão Sistemática', 'Metodológico', 'Revisão Sistemática', 'Livro/Guia', 'Visão', 'Revisão Sistemática', 'Survey', 'Estudo de Caso/Survey', 'Estudo de Múltiplos Casos'],
    'Foco Principal': ['Estratégia/Negócios', 'Cultura/Práticas', 'Cultura/Práticas', 'Métricas de Qualidade', 'Rigor Metodológico', 'Rigor Metodológico', 'Rigor Metodológico', 'Rigor Metodológico', 'Cultura/Práticas', 'Cultura/Práticas', 'Automação/Monitoramento', 'Segurança (DevSecOps)'],
    'País/Região': ['Irlanda', 'Itália', 'Itália', 'Espanha', 'Suécia', 'Canadá', 'Suécia', 'Noruega', 'Paquistão', 'Canadá', 'EUA', 'Suécia']
}
df = pd.DataFrame(data)

df['Tema Agrupado'] = df['Tema Principal'].apply(lambda x: 'Contínua/DevOps' if x == 'Contínua' else 'Experimental/Metodológico')

# GRÁFICO 1: Evolução anual de publicações sobre engenharia contínua vs. experimental

plt.figure(figsize=(10, 6))
sns.countplot(
    data=df, 
    x='Ano', 
    hue='Tema Agrupado', 
    palette={'Contínua/DevOps': '#4CAF50', 'Experimental/Metodológico': '#FF5722'},
    edgecolor='black'
)
plt.title('Evolução Anual de Publicações (2016-2023)', fontsize=14, fontweight='bold')
plt.xlabel('Ano de Publicação', fontsize=12)
plt.ylabel('Número de Artigos', fontsize=12)
plt.legend(title='Tema')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# GRÁFICO 2: Distribuição por tipo de estudo

plt.figure(figsize=(8, 8))

df_tipo_estudo = df['Tipo de Estudo'].value_counts()

df_tipo_estudo.index = df_tipo_estudo.index.str.replace('Estudo de Caso/Survey', 'Estudo de Caso')
df_tipo_estudo.index = df_tipo_estudo.index.str.replace('Estudo de Múltiplos Casos', 'Estudo de Caso')
df_tipo_estudo.index = df_tipo_estudo.index.str.replace('Livro/Guia', 'Visão/Guia')
df_tipo_estudo.index = df_tipo_estudo.index.str.replace('Visão/Roadmap', 'Visão/Guia')
df_tipo_estudo.index = df_tipo_estudo.index.str.replace('Visão', 'Visão/Guia')

df_tipo_estudo = df_tipo_estudo.groupby(df_tipo_estudo.index).sum().sort_values(ascending=False)

plt.pie(
    df_tipo_estudo, 
    labels=df_tipo_estudo.index, 
    autopct='%1.1f%%', 
    startangle=140, 
    colors=sns.color_palette("Set2"),
    wedgeprops={'edgecolor': 'black'}
)
plt.title('Distribuição Percentual por Tipo de Estudo', fontsize=14, fontweight='bold')
plt.show()

# GRÁFICO 3: Principais métricas avaliadas (Múltiplos Focos)

focos_lista = df['Foco Principal'].tolist()

focos_expandidos = []
for foco in focos_lista:
    if 'Rigor Metodológico' in foco:
        focos_expandidos.append('Rigor Metodológico (ESE)')
    elif 'Cultura' in foco or 'Liderança' in foco:
        focos_expandidos.append('Cultura/Fatores Humanos')
    elif 'Automação' in foco or 'Monitoramento' in foco or 'Pipeline' in foco:
        focos_expandidos.append('Automação/Pipeline')
    elif 'Qualidade' in foco or 'Métricas' in foco:
        focos_expandidos.append('Métricas de Qualidade/Entrega')
    elif 'Segurança' in foco:
        focos_expandidos.append('Segurança (DevSecOps)')
    elif 'Estratégia' in foco:
        focos_expandidos.append('Estratégia/Negócios')

focos_df = pd.Series(focos_expandidos).value_counts().reset_index()
focos_df.columns = ['Foco', 'Contagem']

plt.figure(figsize=(12, 6))
sns.barplot(data=focos_df, x='Foco', y='Contagem', palette='viridis', edgecolor='black')
plt.title('Frequência dos Principais Focos/Métricas Avaliadas', fontsize=14, fontweight='bold')
plt.xlabel('Foco da Pesquisa', fontsize=12)
plt.ylabel('Número de Artigos', fontsize=12)
plt.xticks(rotation=15, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# GRÁFICO 4: Mapa comparativo de países ou regiões que mais publicam

plt.figure(figsize=(10, 6))
sns.countplot(data=df, y='País/Região', order=df['País/Região'].value_counts().index, palette='Spectral', edgecolor='black')
plt.title('Distribuição de Artigos por País/Região de Afiliação', fontsize=14, fontweight='bold')
plt.xlabel('Número de Artigos', fontsize=12)
plt.ylabel('País/Região', fontsize=12)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.show()