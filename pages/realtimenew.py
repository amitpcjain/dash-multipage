"""
Real-Time New Dashboard - Full analytics
Route: /dashboard/realtimenew
"""

import dash
from dash import html, dcc, callback
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
from shared.data import get_data

dash.register_page(__name__, path='/realtimenew', name='Real-Time New')

layout = html.Div([
    html.H2("Real-Time Analytics Dashboard", style={'marginBottom': '5px'}),
    html.P("Complete sales analytics • 1-second refresh",
           style={'color': '#666', 'marginBottom': '20px'}),

    # Interval for updates
    dcc.Interval(id='rtn-interval', interval=1000, n_intervals=0),

    # Row 1: Column Chart + Combined Chart
    html.Div([
        html.Div([
            html.Div("Unit Sales by Minute", style={
                'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
                'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
            }),
            dcc.Graph(id='rtn-units-chart', config={'displayModeBar': False}, style={'height': '350px'})
        ], style={
            'background': 'white', 'padding': '20px', 'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)'
        }),

        html.Div([
            html.Div("Demand by Category (Actual vs Forecast)", style={
                'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
                'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
            }),
            dcc.Graph(id='rtn-demand-chart', config={'displayModeBar': False}, style={'height': '350px'})
        ], style={
            'background': 'white', 'padding': '20px', 'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)'
        }),
    ], style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '20px', 'marginBottom': '20px'}),

    # Row 2: Bar Chart + Pie Chart
    html.Div([
        html.Div([
            html.Div("Top 10 Items by Units Sold", style={
                'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
                'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
            }),
            dcc.Graph(id='rtn-items-chart', config={'displayModeBar': False}, style={'height': '350px'})
        ], style={
            'background': 'white', 'padding': '20px', 'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)'
        }),

        html.Div([
            html.Div("Sales Distribution by Category", style={
                'fontSize': '16px', 'fontWeight': '600', 'marginBottom': '15px',
                'paddingBottom': '10px', 'borderBottom': '1px solid #eee'
            }),
            dcc.Graph(id='rtn-pie-chart', config={'displayModeBar': False}, style={'height': '350px'})
        ], style={
            'background': 'white', 'padding': '20px', 'borderRadius': '10px',
            'boxShadow': '0 2px 10px rgba(0,0,0,0.08)'
        }),
    ], style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '20px'})
])

@callback(
    Output('rtn-units-chart', 'figure'),
    Input('rtn-interval', 'n_intervals')
)
def update_units_chart(n):
    df = get_data("unitSalesByMinute")
    if df.is_empty():
        return go.Figure()

    fig = px.bar(df, x='minute', y='totalUnitsSold', color_discrete_sequence=['#667eea'])
    fig.update_layout(
        height=320, margin=dict(l=40, r=20, t=20, b=40),
        xaxis_title="Minute", yaxis_title="Total Units Sold",
        plot_bgcolor='white', paper_bgcolor='white'
    )
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    return fig

@callback(
    Output('rtn-demand-chart', 'figure'),
    Input('rtn-interval', 'n_intervals')
)
def update_demand_chart(n):
    df = get_data("demandByCategory")
    if df.is_empty():
        return go.Figure()

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df['category'].to_list(),
        y=df['totalGrossDemand'].to_list(),
        name='Gross Demand',
        marker_color='#667eea'
    ))
    fig.add_trace(go.Scatter(
        x=df['category'].to_list(),
        y=df['totalForecastDemand'].to_list(),
        name='Forecast Demand',
        mode='lines+markers',
        line=dict(color='#e74c3c', width=3),
        marker=dict(size=8)
    ))
    fig.update_layout(
        height=320, margin=dict(l=40, r=20, t=20, b=40),
        xaxis_title="Category", yaxis_title="Total Demand",
        plot_bgcolor='white', paper_bgcolor='white',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    return fig

@callback(
    Output('rtn-items-chart', 'figure'),
    Input('rtn-interval', 'n_intervals')
)
def update_items_chart(n):
    df = get_data("topItems")
    if df.is_empty():
        return go.Figure()

    fig = px.bar(df, x='totalUnitsSold', y='item_name', orientation='h',
                 color_discrete_sequence=['#00b894'])
    fig.update_layout(
        height=320, margin=dict(l=40, r=20, t=20, b=40),
        xaxis_title="Total Units Sold", yaxis_title="Item Name",
        plot_bgcolor='white', paper_bgcolor='white',
        yaxis={'categoryorder': 'total ascending'}
    )
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    return fig

@callback(
    Output('rtn-pie-chart', 'figure'),
    Input('rtn-interval', 'n_intervals')
)
def update_pie_chart(n):
    df = get_data("categoryDistribution")
    if df.is_empty():
        return go.Figure()

    fig = px.pie(df, values='totalGrossDemand', names='category',
                 color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(height=320, margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor='white')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig