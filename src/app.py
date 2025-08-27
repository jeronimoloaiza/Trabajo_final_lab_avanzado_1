import dash
from dash import dcc, html
from dash.dependencies import Input, Output
from db_connection import get_collection
from data_processing import process_data
import plotly.express as px
import pandas as pd

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Monitoreo Outdoor Heat Transfer"),

    html.H2("Gráficas en tiempo real"),
    dcc.Interval(id="interval", interval=60000, n_intervals=0),  # cada 60 seg
    dcc.Graph(id="pt100-graph"),
    dcc.Graph(id="sht-graph"),
    dcc.Graph(id="irradiance-graph"),

    dcc.DatePickerRange(
        id="date-picker",
        display_format="YYYY-MM-DD",
        start_date_placeholder_text="Inicio",
        end_date_placeholder_text="Fin"
    ),

    html.H2("Gráficas por rango de fechas"),
    dcc.Graph(id="pt100-date-graph"),
    dcc.Graph(id="sht-date-graph"),
    dcc.Graph(id="irradiance-date-graph"),
])


#Callback en tiempo real
@app.callback(
    [Output("pt100-graph", "figure"),
     Output("sht-graph", "figure"),
     Output("irradiance-graph", "figure")],
    Input("interval", "n_intervals")
)
def update_graphs(n):
    collection = get_collection()
    docs = list(collection.find({"server_name": "Heat Transfer V2"}).sort("server_timestamp", -1).limit(200))
    df = process_data(docs)

    fig1 = px.line(df, x="TIMESTAMP", y=['PT100_T1','PT100_T2','PT100_T3','PT100_T4','PT100_T5','PT100_T6'],
                   title="Temperaturas PT100")
    fig2 = px.line(df, x="TIMESTAMP", y=['SHT_T1','SHT_T2','SHT_T3'],
                   title="Temperaturas SHT")
    fig3 = px.line(df, x="TIMESTAMP", y=["IRRADIANCE"],
                   title="Irradiancia")

    return fig1, fig2, fig3


#Callback en que pide un rango de fechas
@app.callback(
    [Output("pt100-date-graph", "figure"),
     Output("sht-date-graph", "figure"),
     Output("irradiance-date-graph", "figure")],
    [Input("date-picker", "start_date"),
     Input("date-picker", "end_date")]
)
def update_date_graphs(start_date, end_date):
    if not start_date or not end_date:
        fig1 = px.line(title="Temperaturas PT100 (selecciona fechas)")
        fig2 = px.line(title="Temperaturas SHT (selecciona fechas)")
        fig3 = px.line(title="Irradiancia (selecciona fechas)")
        return fig1, fig2, fig3

    collection = get_collection()
    query = {
        "server_name": "Heat Transfer V2",
        "server_timestamp": {
            "$gte": start_date,
            "$lte": end_date
        }
    }
    docs = list(collection.find(query))

    if not docs:
        fig1 = px.line(title="Temperaturas PT100 (sin datos en rango)")
        fig2 = px.line(title="Temperaturas SHT (sin datos en rango)")
        fig3 = px.line(title="Irradiancia (sin datos en rango)")
        return fig1, fig2, fig3
    df = pd.DataFrame(docs)
    df_sensors = pd.DataFrame(df["d"].to_list())
    d_cols = [
        "pt100_1","pt100_2","pt100_3","pt100_4","pt100_5",
        "pt100_6","pt100_7","pt100_8","pt100_9",
        "sht_1","sht_2","sht_3",
        "irradiance_1","irradiance_2","irradiance_3",
        "d_timestamp", "extra_1","extra_2","extra_3"
    ]

    d_expanded = pd.DataFrame(df["d"].tolist(), columns=d_cols)
    df = pd.concat([df, d_expanded], axis=1)
    df["server_timestamp"] = pd.to_datetime(df["server_timestamp"])
    df_sensors = df_sensors.rename(columns={
        0: "PT100_T1",
        1: "PT100_T2",
        2: "PT100_T3",
        3: "PT100_T4",
        4: "PT100_T5",
        5: "PT100_T6",
        9: "SHT_T1",
        10: "SHT_T2",
        11: "SHT_T3",
        12: "IRRADIANCE"
    })
    df = pd.concat([df.drop(columns=["d"]), df_sensors], axis=1)
    df["server_timestamp"] = pd.to_datetime(df["server_timestamp"])
    fig1 = px.line(df, x="server_timestamp",
               y=['PT100_T1','PT100_T2','PT100_T3','PT100_T4','PT100_T5','PT100_T6'],
               title="Temperaturas PT100")

    fig2 = px.line(df, x="server_timestamp",
                   y=['SHT_T1','SHT_T2','SHT_T3'],
                   title="Temperaturas SHT")
    
    fig3 = px.line(df, x="server_timestamp",
                   y=['IRRADIANCE'],
                   title="Irradiancia")
    
    return fig1, fig2, fig3

if __name__ == "__main__":
    app.run(debug=True, port=8051)
