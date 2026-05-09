import pandas as pd
import requests

from dateutil.relativedelta import relativedelta
from datetime import datetime

# =========================
# CONFIGURAÇÃO
# =========================

BASE_DATE = datetime.strptime("2024-01-01", "%Y-%m-%d").date()
final_date = BASE_DATE + relativedelta(months=12)

URL = "https://api-dados-abertos.cearatransparente.ce.gov.br/transparencia/contratos/contratos"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

# =========================
# EXTRAÇÃO PAGINADA
# =========================

all_data = []

page = 1

while True:

    print(f"Extraindo página {page}...")

    params = {
        "page": page,
        "data_assinatura_inicio": BASE_DATE.strftime("%d/%m/%Y"),
        "data_assinatura_fim": final_date.strftime("%d/%m/%Y")
    }

    response = requests.get(
        URL,
        params=params,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    json_data = response.json()

    # Dados da página atual
    page_data = json_data.get("data", [])

    # Se não houver dados, encerra
    if not page_data:
        print("Fim da paginação.")
        break

    all_data.extend(page_data)

    print(f"Página {page} -> {len(page_data)} registros")

    page += 1

# =========================
# DATAFRAME FINAL
# =========================

df = pd.DataFrame(all_data)

print(f"\nTotal de registros: {len(df)}")

print(df.head())

df.to_csv(f"contratos_{BASE_DATE}_ate_{final_date}.csv", sep=";", encoding="utf-8-sig", index=False)