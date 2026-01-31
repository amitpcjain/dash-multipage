"""
Home page - Dashboard landing page
Route: /dashboard/
"""

import dash
from dash import html, dcc

dash.register_page(__name__, path='/', name='Home')

layout = html.Div([
    html.H1("Welcome to Dashboard App", style={'marginBottom': '10px'}),
    html.P("Select a dashboard from the navigation above or click below:",
           style={'color': '#666', 'marginBottom': '30px'}),

    # Dashboard cards
    html.Div([
        # Card 1: Real-Time Grid
        html.Div([
            html.H3("Real-Time Grid", style={'marginBottom': '10px', 'color': '#667eea'}),
            html.P("Unit sales by minute with data grid", style={'color': '#666', 'marginBottom': '15px'}),
            html.Ul([
                html.Li("Column chart: Sales by minute"),
                html.Li("Data table with sorting/filtering"),
                html.Li("1-second refresh interval")
            ], style={'color': '#888', 'paddingLeft': '20px', 'marginBottom': '15px'}),
            dcc.Link(
                html.Button("Open Dashboard", style={
                    'backgroundColor': '#667eea',
                    'color': 'white',
                    'border': 'none',
                    'padding': '10px 20px',
                    'borderRadius': '5px',
                    'cursor': 'pointer'
                }),
                href="/dashboard/realtimegrid"
            )
        ], style={
            'background': 'white',
            'padding': '25px',
            'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)',
            'flex': '1'
        }),

        # Card 2: Real-Time New
        html.Div([
            html.H3("Real-Time New", style={'marginBottom': '10px', 'color': '#764ba2'}),
            html.P("Complete sales analytics dashboard", style={'color': '#666', 'marginBottom': '15px'}),
            html.Ul([
                html.Li("Unit sales by minute"),
                html.Li("Demand by category (actual vs forecast)"),
                html.Li("Top 10 items"),
                html.Li("Category distribution pie chart")
            ], style={'color': '#888', 'paddingLeft': '20px', 'marginBottom': '15px'}),
            dcc.Link(
                html.Button("Open Dashboard", style={
                    'backgroundColor': '#764ba2',
                    'color': 'white',
                    'border': 'none',
                    'padding': '10px 20px',
                    'borderRadius': '5px',
                    'cursor': 'pointer'
                }),
                href="/dashboard/realtimenew"
            )
        ], style={
            'background': 'white',
            'padding': '25px',
            'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)',
            'flex': '1'
        }),
    ], style={
        'display': 'flex',
        'gap': '20px',
        'flexWrap': 'wrap'
    })
])