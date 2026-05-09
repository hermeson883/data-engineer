import pandas as pd
import requests
import datetime
from dateutil.relativedelta import relativedelta
import csv

# Data base para 
BASE_DATE = datetime.datetime(2025, 1, 1).date()

# Pegando a data inicial e incrementando em 12 meses (1 ano)
end_date = BASE_DATE + relativedelta(months=12)

# Api para realizar a consulta de convênios
URL = "https://api-dados-abertos.cearatransparente.ce.gov.br/transparencia/contratos/contratos"

# Página que irá começar a coleta de dados
page = 1

# Array que irá armazenar os dados da API
api_data = []

# Loop para iterar sobre todas as páginas da API em um determinado espaço de tempo
while True:

    # Configurações de paramêtros para a API
    params_configuration = {
        "page": page,
        "data_assinatura_inicio": BASE_DATE.strftime("%d/%m/%Y"),
        "data_assinatura_fim": end_date.strftime("%d/%m/%Y")
    }

    # Realizando a consulta na API
    raw_data = requests.get(URL, params=params_configuration)

    # Caso o resultado da consulta seja 200 ele irá realizar a transformação dos dados em json
    if raw_data.status_code == 200:

        print(f'Consulta realizada com sucesso na página {page} (Contratos)')

        # Pegando os dados da API em formato json
        json_data = raw_data.json()

        # Pagina atual VS total de paginas
        print(json_data["sumary"]["current_page"], "de", json_data["sumary"]["total_pages"])

        # Adicionando o resultado da página atual ao array de dados
        api_data.extend(json_data["data"])

    # Verificando se existe mais páginas para realizar requisições
    if page >=json_data["sumary"]["total_pages"]:
        break
    
    # Incrementando +1 página
    page += 1

# Transformando os dados em DataFrame
df = pd.DataFrame(api_data)

# Visualizando as 10 primeiras linhas
df.head()

# Transformando o dados em CSV
df.to_csv(
    f"contratos_{BASE_DATE}_até_{end_date}.csv",
    sep=";",
    encoding="utf-8-sig",
    index=False,
    quoting=csv.QUOTE_ALL,
    escapechar="\\",
    lineterminator="\n"
)