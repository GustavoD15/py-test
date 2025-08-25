import pandas as pd

dados = {
    'Nome': ['Alice', 'Bruno', 'Carla', 'Daniel'],
    'Idade': [25, 30, 22, 35],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'São Paulo']
}

df = pd.DataFrame(dados)

print("DataFrame Original:")
print(df)

print("\nColunas 'Nome' e 'Idade':")
print(df[['Nome', 'Idade']])

print("\nPessoas com mais de 25 anos:")
print(df[df['Idade'] > 25])