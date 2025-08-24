import pandas as pd

def process_data(docs):
    keys = [
        'PT100_T1', 'PT100_T2', 'PT100_T3', 'PT100_T4', 'PT100_T5', 'PT100_T6',
        'SHT_T1', 'SHT_T2', 'SHT_T3',
        'SHT_H1', 'SHT_H2', 'SHT_H3',
        'IRRADIANCE', 'WINDDIRECTION', 'WINDSPEED',
        'START_TIMESTAMP', 'START_SECONDS', 'READED_SECONDS', 'ARDUINO_FREE_MEMORY'
    ]

    # Convertir lista de documentos a DataFrame
    df = pd.DataFrame.from_dict(docs)

    # Expandir lista "d" en columnas
    df[keys] = pd.DataFrame(df["d"].tolist(), index=df.index)

    # Usamos "server_timestamp" como TIMESTAMP
    df["TIMESTAMP"] = pd.to_datetime(df["server_timestamp"], errors="coerce")

    # Dejamos solo lo necesario
    df = df.drop(columns=["_id", "d", "n", "server_name", "server_timestamp"], errors="ignore")

    return df
