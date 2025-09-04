from dash import Dash, html, dcc, Output, Input, State
import dash_bootstrap_components as dbc

from components.filters import get_date_filter, get_country_date_marketplace_filters, get_sku_filter

from auth.auth import is_auth
from layouts.login import login_layout
from layouts.main import main_layout
from layouts.dashboard import dashboard_content
from layouts.calculator import calculator_content
from layouts.inventory import inventory_content
from layouts.maintenance import maintenance_layout


from callbacks import calcallback, dashboardcallback, invcallback, login


# Initialize the app
app = Dash(__name__,external_stylesheets=[dbc.themes.BOOTSTRAP,'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css'],suppress_callback_exceptions=True,index_string="""
    <!DOCTYPE html>
    <html>
        <head>
            {%metas%}
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>{%title%}</title>
            {%favicon%}
            {%css%}
        </head>
        <body>
            <script>
            if (/Mobi|Android|iPhone/i.test(navigator.userAgent)) {
                document.body.innerHTML = "<h3>This application is not available on mobile devices.</h3>";
            }
            </script>
            {%app_entry%}
            <footer>
                {%config%}
                {%scripts%}
                {%renderer%}
            </footer>
        </body>
    </html>
    """)``

# Maintenance Mode
MAINTENANCE_MODE = True

# App layout
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    dcc.Location(id='redirect-login', refresh=True),
    html.Div(id='page-content'),
    html.Div([
        get_country_date_marketplace_filters(), get_sku_filter()
    ], style={'display': 'none'}),
    dcc.Store(id='session-store', storage_type='session'),
    dcc.Store(id='filtered-dfs', storage_type='session'),
    dcc.Store(id='f-filtered-dfs', storage_type='session'),
    dcc.Store(id='calc-filtered-dfs', storage_type='session'),
    dcc.Store(id='inv-filtered-dfs', storage_type='session')
])

server = app.server

@app.callback(
        Output('page-content', 'children'),
        Input('url', 'pathname'),
        State('session-store', 'data'),
        )

def display_page(pathname, session_data):

    if MAINTENANCE_MODE and pathname in ["/", ""]:
        return maintenance_layout()

    if pathname == '/login':
        return login_layout(), []

    if not is_auth(session_data):
        return login_layout()

    if pathname == '/overview':
        return main_layout("Dashboard", dashboard_content(), filters=get_country_date_marketplace_filters())

    # Future pages: calculator, inventory, etc.
    if pathname == '/calculator':
        return main_layout("Payment overview", calculator_content(), filters=get_date_filter())

    if pathname == '/inventory':
        return main_layout("Inventory Overview", inventory_content(), filters=get_sku_filter())

    return html.H6("404 - Contact administrator", className='small-sans')

# Run the app
if __name__ == '__main__':
    app.run(debug=False, port=8050)
