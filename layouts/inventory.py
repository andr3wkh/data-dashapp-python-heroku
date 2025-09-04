from dash import html, dcc
import dash_bootstrap_components as dbc
from components.cards import upper_card
from dash import dash_table

def inventory_content():
    return html.Div([
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    dbc.Row([
                        dbc.Col(upper_card('Total inventory Quantity', '0', 'total-inventory-qty'), md=6),
                        dbc.Col(upper_card('Total Products', '0', 'total-products'), md=6)
                    ], className='mb-4'),
                    dbc.Row([
                        dbc.Col(upper_card('Products in stock', '0', 'products-in-stock'), md=6),
                        dbc.Col(upper_card('Products out of stock', '0', 'products-out-stock'), md=6)
                    ], className='mb-4'),
                ], md=9),
                dbc.Col([
                    dcc.Graph(id='product-availability-gauge', style={'height': '240px'})
                ], md=3)
            ]),
        ], fluid=True),

        html.Hr(),

        dash_table.DataTable(
            id='invtable',
            style_table={'overflowX': 'auto'},
            style_header={'textAlign': 'center', 'fontWeight': 'bold'},
            page_size=30
        )
    ])
