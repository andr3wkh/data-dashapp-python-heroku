from dash import html, dcc, dash_table
import dash_bootstrap_components as dbc
from components.cards import upper_card, lower_card

def calculator_content():
    return html.Div([
        dbc.Container([
            # Top row - blue cards
            dbc.Row([
                dbc.Col(upper_card('Gross Revenue', '0', 'gross-revenue-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(upper_card('VAT', '0', 'vat-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(upper_card('Marketplace fee', '0', 'mp-fees-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(upper_card('Meezy Fee', '0', 'meezy-fee'), xs=12, sm=6, md=3, className='mb-3')
            ], className='g-3'),

            dbc.Row([
                dbc.Col(lower_card('Net Revenue', '0', 'net-revenue-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(lower_card('Gross Refund Value', '0', 'gross-refund-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(lower_card('Refunded Costs', '0', 'refunded-costs-calc'), xs=12, sm=6, md=3, className='mb-3'),
                dbc.Col(lower_card('Payout', '0', 'payout-calc'), xs=12, sm=6, md=3, className='mb-3')
            ], className='g-3')
        ], fluid=True, className='px-3'),
        html.Hr(),
        dbc.Container([
            html.H5("Orders breakdown by costs", className="table-title mb-3"),
            dash_table.DataTable(id='orders-datatable-calc', style_table={'overflowX': 'auto'},style_header={'textAlign':'center','fontWeight': 'bold'}, page_size=10),
            html.Hr(),
            html.H5("Returns breakdown", className="table-title mb-3"),
            dash_table.DataTable(id='refunds-datatable-calc', style_table={'overflowX': 'auto'},style_header={'textAlign':'center','fontWeight': 'bold'}, page_size=10)
        ], fluid=True, className='px-3 mt-4')
    ])
