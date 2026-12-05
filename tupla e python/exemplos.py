#1)Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.
coordenadas = (40.7128, -74.0060)  # Exemplo de coordenadas para Nova York
latitude, longitude = coordenadas  # Desempacotando a tupla em duas variáveis
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")

# Tentando mudar um valor (isso resultará em um erro)
# coordenadas[0] = 41.8781  
# Erro: 'tuple' object does not support item assignment