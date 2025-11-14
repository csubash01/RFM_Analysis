import pandas as pd
import dash
from dash import dcc, html, dash_table, Input, Output
import plotly.express as px

# Load your datasetcsv
df = pd.read_csv('cust_segementation.csv')  # adjust path if needed


# Initialize Dash app
app = dash.Dash('CUSTOMER_SEGMENTATION')
app.title = "RFM Customer Segmentation"

# App layout
app.layout = html.Div([
    html.H1("RFM Customer Dashboard", style={"textAlign": "center"}),

    html.Label("Select Segment:"),
    dcc.Dropdown(
        id='segment-filter',
        options=[{'label': seg, 'value': seg} for seg in sorted(df['Segment'].unique())],
        placeholder="Select a segment",
        clearable=True,
        multi=True
    ),

    html.Br(),
    html.H2("Customer Data"),
    dash_table.DataTable(
        id='customer-table',
        columns=[{"name": i, "id": i} for i in df.columns],
        data=df.to_dict('records'),
        page_size=10,
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left'},
    ),

    html.Br(),
    html.Div([
        dcc.Graph(id='recency-plot', style={"display": "inline-block", "width": "32%"}),
        dcc.Graph(id='frequency-plot', style={"display": "inline-block", "width": "32%"}),
        dcc.Graph(id='monetary-plot', style={"display": "inline-block", "width": "32%"}),
    ])
])

# Callbacks
@app.callback(
    Output('customer-table', 'data'),
    Output('recency-plot', 'figure'),
    Output('frequency-plot', 'figure'),
    Output('monetary-plot', 'figure'),
    Input('segment-filter', 'value'),
)
def update_dashboard(selected_segment):
    if selected_segment:
        filtered_df = df[df['Segment'].isin(selected_segment)]
    else:
        filtered_df = df

    rec_fig = px.histogram(filtered_df, x='Recency', nbins=20, title='Recency Distribution')
    freq_fig = px.histogram(filtered_df, x='Frequency', nbins=20, title='Frequency Distribution')
    mon_fig = px.histogram(filtered_df, x='Monetary', nbins=20, title='Monetary Distribution')

    return filtered_df.to_dict('records'), rec_fig, freq_fig, mon_fig

# Run app
if __name__ == '__main__':
    app.run(debug=True)
