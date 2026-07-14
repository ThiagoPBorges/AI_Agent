import pandas as pd

# Adicione o parâmetro encoding='latin1' (ou 'cp1252')
df_dados_tse = pd.read_csv(r'database\perfil_eleitorado_ATUAL.csv', encoding='latin1', sep=';')

print(df_dados_tse.info())
print(df_dados_tse.head())