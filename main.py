import pandas as pd
from collections import Counter
from datetime import datetime

# Diretório base
diretorio = r'C:\HD\ESTUDO GERAL 2025\ESTUDOS EM GERAL GRADE 3 SEMENTRES 2025\1. Python\4. Estudo de Python base\6. Projeto Real ETL\ETL_sms_credipa\Database'

# Ler a base CSV
base_sms = pd.read_csv(
    f'{diretorio}/base_sms_cedipar.csv',
    sep=';',
    encoding='utf-8'
)

# Verificar quantidade de linhas e colunas
print("Quantidade de linhas e colunas:", base_sms.shape)

# Renomear colunas
base_sms.columns = [
    'destination',
    'nome',
    'data_hora',
    'coluna_branco',
    'código'
]

# 1 - Acrescentar o número 55 na frente dos números
base_sms['destination'] = ('55' + base_sms['destination'].astype(str)).astype('int64')

# 2 - Remover as colunas desnecessárias
base_sms = base_sms.drop(columns=['data_hora', 'coluna_branco'])

# 3 - Pegar apenas o que está antes da vírgula na coluna 'nome'
base_sms['nome'] = base_sms['nome'].str.split(',', n=1).str[0]

# 4 - Criar coluna 'validação' com valor fixo
base_sms['validação'] = 'SMS ENVIADO'

# Validar os 10 primeiros registros
print(base_sms.head(10))

# Obter data de hoje para os arquivos
data_hoje = datetime.today().strftime('%Y-%m-%d')

# Gerar arquivo CSV RCS_CARTEIRA com destination e nome
rcs_columns = ['destination', 'nome']

rcs_filename = f'{diretorio}/RCS_CARTEIRA_{data_hoje}.csv'

base_sms[rcs_columns].to_csv(rcs_filename, sep=';', index=False, encoding='utf-8')

# Mala direta 
md_columns = ['código', 'validação']

md_filename = f'{diretorio}/MD_CARTEIRA_{data_hoje}.xlsx'  # Agora com .xlsx

# Salva como Excel moderno (.xlsx)
base_sms[md_columns].to_excel(md_filename, index=False, engine='openpyxl')

print("Arquivos gerados com sucesso:")

print("-", rcs_filename)

print("-", md_filename)
