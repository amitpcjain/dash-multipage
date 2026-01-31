"""
Multi-Page Dash Application
Routes: /dashboard/home, /dashboard/realtimegrid, /dashboard/realtimenew
"""

import dash
from dash import html, dcc
from shared.data import start_data_fetcher

# Start background data fetcher
start_data_fetcher()

# Initialize Dash app with pages
app = dash.Dash(
    __name__,
    use_pages=True,
    pages_folder="pages",
    url_base_pathname='/dashboard/'
)

# Main layout with navigation
app.layout = html.Div([
    # Navigation bar
    html.Div([
        html.Div([
            html.H2("Dashboard App", style={'margin': '0', 'display': 'inline-block'}),
            html.Div([
                dcc.Link("Home", href="/dashboard/", style={
                    'marginLeft': '30px', 'color': 'white', 'textDecoration': 'none'
                }),
                dcc.Link("Real-Time Grid", href="/dashboard/realtimegrid", style={
                    'marginLeft': '20px', 'color': 'white', 'textDecoration': 'none'
                }),
                dcc.Link("Real-Time New", href="/dashboard/realtimenew", style={
                    'marginLeft': '20px', 'color': 'white', 'textDecoration': 'none'
                }),
            ], style={'display': 'inline-block', 'verticalAlign': 'middle'})
        ], style={'maxWidth': '1200px', 'margin': '0 auto'})
    ], style={
        'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'color': 'white',
        'padding': '15px 20px',
        'marginBottom': '20px'
    }),

    # Page content
    html.Div([
        dash.page_container
    ], style={'maxWidth': '1200px', 'margin': '0 auto', 'padding': '0 20px'})
], style={
    'fontFamily': '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
    'backgroundColor': '#f5f6fa',
    'minHeight': '100vh'
})

if __name__ == '__main__':
    print("Starting Multi-Page Dash App...")
    print("Routes:")
    print("  - http://localhost:8050/dashboard/")
    print("  - http://localhost:8050/dashboard/realtimegrid")
    print("  - http://localhost:8050/dashboard/realtimenew")
    app.run(debug=True, host='0.0.0.0', port=8050)