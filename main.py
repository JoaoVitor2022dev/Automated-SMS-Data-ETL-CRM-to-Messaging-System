import pandas as pd
from collections import Counter

base_sms = pd.read_csv(
    'C:/HD/ESTUDO GERAL 2025/ESTUDOS EM GERAL GRADE 3 SEMENTRES 2025/1. Python/4. Estudo de Python base/6. Projeto Real ETL/ETL_sms_credipa/Database/base_sms_cedipar.csv',
    sep=';',
    encoding='utf-8'
)

# Primeiro precisamos verificar a quantidade de registro e a quantidade de coluna 
print("Quantidade de linhas e colunas:", base_sms.shape)

# Numero de linhas tem 405 e numero de colunas são 4

# base_sms_credipar = base_sms
base_sms.columns = [
    'destination',
    'nome',
    'data_hora',
    'coluna',
    'código'
]

# PROCESSO DE ETL 

# 1 - acrescentar o numero de 55 na frente de base de dados de número 
base_sms['destination'] = '55' + base_sms['destination'].astype(str)

# Validar os 10 primeiros registro da base de dados  
print(base_sms.head(10))


# Salvar os dados prontos para ser enviados no sistema da sinsh
base_sms.to_csv(
    'C:/HD/ESTUDO GERAL 2025/ESTUDOS EM GERAL GRADE 3 SEMENTRES 2025/1. Python/4. Estudo de Python base/6. Projeto Real ETL/ETL_sms_credipa/Database/base_sms_cedipar_atualizado.csv',
    sep=';',
    index=False,
    encoding='utf-8'
)


