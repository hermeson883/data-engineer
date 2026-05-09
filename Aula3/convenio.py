import pandas as pd
import requests
import requests
from dateutil.relativedelta import relativedelta
from datetime import datetime

# Data inicial
BASE_DATE = datetime.strptime("2024-01-01", "%Y-%m-%d").date()

# Data inicial + 12 meses (1 ano)
final_date = BASE_DATE  + relativedelta(months=12)

print(f"""
    * Começando a extração de dados do portal de transparência do Ceará.
    * Extraindo os dados de contratos assinados entre {BASE_DATE} e {final_date}.
""")

URL = f"https://api-dados-abertos.cearatransparente.ce.gov.br/transparencia/contratos/contratos"

params = {
    "page": "1",
    "data_assinatura_inicio": BASE_DATE.strftime("%d/%m/%Y"),
    "data_assinatura_fim": final_date.strftime("%d/%m/%Y")
}

raw_data = requests.get(URL, params=params)
data = raw_data.json()

df = pd.DataFrame(data["data"])

print(df)