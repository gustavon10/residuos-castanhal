import os
import pandas as pd
import sidrapy as sdr
import matplotlib.pyplot as plt

df = sdr.get_table(
    table_code='6892',  # Código da tabela
    territorial_level='6',  # Nível municipal
    ibge_territorial_code='1502400',  # Código IBGE de Castanhal-PA
    variable='1000381',  # Percentual do total geral
    classification='67',  # Classificação do destino do lixo
    categories='2520,72120,72121,72122,72123,72124,1091'  # Códigos das categorias
)

df.columns = df.iloc[0]
df = df.iloc[1:]
df = df[['Destino do lixo', 'Valor']]
df['Valor'] = pd.to_numeric(df['Valor'])
df = df.drop(index=1)

# Inverter a ordem do DataFrame
df = df[::-1]

# Criar gráfico de barras horizontais com rodapé da fonte
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(df["Destino do lixo"], df["Valor"], color=plt.cm.tab20.colors)

# Adicionar rótulos de valor nas barras
for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.5, bar.get_y() + bar.get_height()/2,
            f"{width:.2f}%", va='center', fontsize=9)

# Título e rótulos
ax.set_title("Destino do lixo de Castanhal-PA", fontsize=14)
ax.set_xlabel("Percentual (%)")

# Adicionar fonte no rodapé à esquerda
plt.figtext(0.01, 0.01, "Fonte: IBGE, SIDRA - 2022", ha="left", fontsize=9, style='italic')

plt.tight_layout()

os.makedirs('output', exist_ok=True) 

plt.savefig('output/destino_lixo_castanhal.png', dpi=300)

plt.show()