"""
Real-Time Grid Dashboard
Route: /dashboard/realtimegrid
"""

import dash
from dash import html, dcc, dash_table, callback
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
from shared.data import get_data

dash.register_page(__name__, path='/realtimegrid', name='Real-Time Grid')

layout = html.Div([
    html.H2("Real-Time Grid Dashboard", style={'marginBottom': '5px'}),
    html.P("Unit sales by minute with data grid • 1-second refresh",
           style={'color': '#666', 'marginBottom': '20px'}),

    # Interval for updates
    dcc.Interval(id='rtg-interval', interval=1000, n_intervals=0),

    # Chart
    html.Div([
        html.Div("Unit Sales by Minute", style={
            'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
            'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
        }),
        dcc.Graph(id='rtg-chart', config={'displayModeBar': False}, style={'height': '350px'})
    ], style={
        'background': 'white',
        'padding': '20px',
        'borderRadius': '10px',
        'boxShadow': '0 2px 10px rgba(0,0,0,0.08)',
        'marginBottom': '20px'
    }),

    # Data Table
    html.Div([
        html.Div("Sales Data Grid", style={
            'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
            'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
        }),
        dash_table.DataTable(
            id='rtg-table',
            columns=[
                {"name": "Minute", "id": "minute"},
                {"name": "Total Units Sold", "id": "totalUnitsSold"}
            ],
            style_table={'overflowX': 'auto'},
            style_cell={'textAlign': 'left', 'padding': '12px'},
            style_header={'backgroundColor': '#f8f9fa', 'fontWeight': 'bold'},
            style_data_conditional=[
                {'if': {'row_index': 'odd'}, 'backgroundColor': '#f8f9fa'}
            ],
            page_size=10,
            sort_action='native',
            filter_action='native'
        )
    ], style={
        'background': 'white',
        'padding': '20px',
        'borderRadius': '10px',
        'boxShadow': '0 2px 10px rgba(0,0,0,0.08)'
    })
])

@callback(
    Output('rtg-chart', 'figure'),
    Input('rtg-interval', 'n_intervals')
)
def update_chart(n):
    df = get_data("unitSalesByMinute")
    if df.is_empty():
        return go.Figure()

    fig = px.bar(df, x='minute', y='totalUnitsSold', color_discrete_sequence=['#667eea'])
    fig.update_layout(
        height=320,
        margin=dict(l=40, r=20, t=20, b=40),
        xaxis_title="Minute",
        yaxis_title="Total Units Sold",
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    return fig

@callback(
    Output('rtg-table', 'data'),
    Input('rtg-interval', 'n_intervals')
)
def update_table(n):
    df = get_data("unitSalesByMinute")
    if df.is_empty():
        return []
    return df.to_dicts()