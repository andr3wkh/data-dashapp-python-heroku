from dash import html
import dash_bootstrap_components as dbc

def maintenance_layout():
    return dbc.Container([
        html.Div([
            html.Img(
                src='/assets/meezy-logo.png',
                style={'height': '100px', 'marginBottom': '30px'}
            ),
            html.P(
                "Our full experience is coming soon... Join us now at",
                style={
                    "color": "#ffffff",
                    "fontSize": "18px",
                    "marginBottom": "10px"
                }
            ),
            html.A(
                "www.meezy.eu",
                href="https://www.meezy.eu/",
                target="_blank",
                style={
                    "color": "#ffd4a3",
                    "fontWeight": "bold",
                    "textDecoration": "underline",
                    "fontSize": "18px"
                }
            ),
        ], className="text-center"),
    ],
    fluid=True,
    style={
        "height": "100vh",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "backgroundColor": "#03336e"
    })
