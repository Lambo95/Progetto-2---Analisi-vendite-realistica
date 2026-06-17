import pandas as pd
import numpy as np
import time
import os

# Parte 1 – Crea i seguenti DataSet
# 1. Ordini.csv: 100.000 righe con ClienteID, ProdottoID, Quantità e DataOrdine.
# 2. prodotti.json: 20 prodotti con Categoria e Fornitore.
# 3. clienti.csv: 5.000 clienti con Regione e Segmento.

#Creo cartella
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
cartella = os.path.join(BASE_DIR, "dati")
os.makedirs(cartella, exist_ok=True)

#imposto seed per riproducilità
np.random.seed(42)

#1.

N=100_000
dataRange = pd.date_range("01/01/2025","31/12/2025",freq="D")
df_csv = pd.DataFrame({
    "ClienteID": np.arange(1,N+1),
    "ProdottoID": np.random.randint(1,1489, size=N),
    "Quantità": np.random.randint(1,355, size=N),
    "DataOrdine": np.random.choice(dataRange,N)
})

#salvo csv
percorso = os.path.join(cartella, "Ordini.csv")
df_csv.to_csv(percorso, index=False)

#2

df_json = pd.DataFrame({
    "ProdottoID": np.random.randint(1,1489, size=20),
    "Prodotti": np.random.choice(["P1","P2","P3","P4","P5"],20),
    "Categoria": np.random.choice(["A","B","C","D"],20),
    "Fornitore": np.random.choice(["F1","F2","F3","F4","F5"],20)
})

#Salvo json
percorso = os.path.join(cartella, "prodotti.json")
df_json.to_json(percorso, orient="records", indent=4)

#3

N = 5000

regioni = ["Nord", "Centro", "Sud", "Isole"]
segmenti = ["Standard", "Premium", "VIP"]

df_csv_2 = pd.DataFrame({
    "ClienteID": np.arange(1, N+1),
    "Regione": np.random.choice(regioni, N),
    "Segmento": np.random.choice(segmenti, N, p=[0.7, 0.25, 0.05])  # VIP più rari
})

#salvo csv
percorso = os.path.join(cartella, "Clienti.csv")
df_csv_2.to_csv(percorso, index=False)

# Parte 2 – Creare un DataFrame unificato
# 4. Unisci ordini.
# 5. Unisci prodotti.
# 6. Unisci clienti

#leggo
df_ordini = pd.read_csv(os.path.join(cartella, "Ordini.csv"))
df_prodotti = pd.read_json(os.path.join(cartella, "prodotti.json"))
df_clienti = pd.read_csv(os.path.join(cartella, "Clienti.csv"))

#unisco - merge
df = df_ordini.merge(df_prodotti,how="left",on="ProdottoID").merge(df_clienti, how="left",on="ClienteID")

print(df.head())

# Parte 3 – Ottimizzazione
# 7. Ottimizzare i tipi di dato.
# 8. Ottimizzare l’uso della memoria.

#controllo uso memoria prima dell'ottimizzazione
print("Memoria prima ottimizzazione: ", df.info(memory_usage="deep"))

df["ClienteID"] = df["ClienteID"].astype("int16")
df["ProdottoID"] = df["ProdottoID"].astype("int16")
df["Quantità"] = df["Quantità"].astype("int16")

cat_cols = ["Prodotti", "Categoria", "Fornitore", "Regione", "Segmento"]

for col in cat_cols:
    df[col] = df[col].astype("category")

df["DataOrdine"] = pd.to_datetime(df["DataOrdine"])

#controllo uso memoria dopo dell'ottimizzazione
print("Memoria dopo ottimizzazione: ",df.info(memory_usage="deep"))
 
# Parte 4 – Creare colonne e filtra i dati
# 9. Crea una colonna calcolata (ValoreTotale = Prezzo * Quantità).
# 10. Filtrare ordini con ValoreTotale > 100 e clienti

df["Prezzo"] = np.random.uniform(5, 500, size=100_000).astype("float32")

df["ValoreTotale"] = df["Prezzo"] * df["Quantità"]

subset_df = df[(df["ValoreTotale"] > 100) & (df["ClienteID"].notna())].copy()

print(subset_df.head())
