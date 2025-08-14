import pandas as pd
import matplotlib.pyplot as plt

# Caminho completo da planilha
file_path = r'C:\Unimax 2025\pythonIA\leitura1.xlsx'
# Ler a planilha (aqui estamos usando um arquivo .xlsx)
df = pd.read_excel(file_path, header=1)
# Exibir as primeiras linhas para verificar como os dados estão
print(df.head())
# Pegar os rótulos (primeira linha após o cabeçalho)
categorias = df.columns.tolist()
# Pegar os valores (linha 2 ou as linhas abaixo do cabeçalho)
valores = df.iloc[0].tolist()  # Aqui estamos pegando os valores da primeira linha após o cabeçalho
# Criando o gráfico de barras
plt.bar(categorias, valores)
# Títulos e rótulos
plt.title('Gráfico de Barras')
plt.xlabel('Categorias')
plt.ylabel('Valores')
# Mostrar o gráfico
plt.show()
