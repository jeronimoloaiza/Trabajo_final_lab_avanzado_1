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
    dcc.Interval(id="interval", interval=60000, n_intervals=0),  # cada 60 seg
    dcc.Graph(id="pt100-graph"),
    dcc.Graph(id="sht-graph"),
    dcc.Graph(id="irradiance-graph"),
])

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

if __name__ == "__main__":
    app.run(debug=True, port=8051)

