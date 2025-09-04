import dash_bootstrap_components as dbc
from dash import html

# color scheme based on card ID ##text-warning needs to be adjsuted dynamically based on (text warnging or text success)
def upper_card(title, value, id=None):
    return dbc.Card(
        dbc.CardBody([
            html.H6(title, className="card-title text-center"),
            html.H2(value, id=f"{id}", className="text-center"),
        ]),
        style={
            "backgroundColor": "#dbe5ff",
            "borderRadius": "10px",
            "margin": "10px",
            "boxShadow": "0px 4px 10px rgba(0, 0, 0, 0.1)",
            "height": "100px"
        }
    )


def lower_card(title, value, id=None):
    return dbc.Card(
        dbc.CardBody([
            html.H6(title, className="card-title text-center"),
            html.H2(value, id=f"{id}", className="text-center"),
        ]),
        style={
            "backgroundColor": "#ffeceb",
            "borderRadius": "10px",
            "margin": "10px",
            "boxShadow": "0px 4px 10px rgba(0, 0, 0, 0.1)",
            "height": "100px"
        }
    )
