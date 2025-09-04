from dash import html, dcc, dash_table
import dash_bootstrap_components as dbc
from components.cards import upper_card, lower_card

def dashboard_content():
    return html.Div([
        dbc.Container([
            dbc.Row([
                dbc.Col(upper_card('Gross Revenue', '0', 'gross-revenue'), md=3),
                dbc.Col(upper_card('Order Count', '0', 'order-count'), md=3),
                dbc.Col(upper_card('Item Count', '0', 'item-count'), md=3),
                dbc.Col(upper_card('Average Order Value', '0', 'avg-order-value'), md=3),
            ], className='mb-4'),
            dbc.Row([
                dbc.Col(lower_card('Net Revenue', '0', 'net-revenue'), md=6),
                dbc.Col(lower_card('Net Revenue %', '0', 'net-revenue-percent'), md=6),
            ], className='mb-4')
        ], fluid=True),
        html.Hr(),
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H4('Revenue per Product', className='text-center'),
                    dcc.Graph(id='revenue-per-product', config={'displayModeBar': False}, className='card-graph')
                ], md=6),
                dbc.Col([
                    html.H4('Orders per Marketplace', className='text-center'),
                    dcc.Graph(id='area-chart-orders-by-marketplace', config={'displayModeBar': False}, className='card-graph')
                ], md=6),
            ])
        ]),
        html.Hr(),
        html.H5("Orders overview", className="table-title mb-3"),
        dash_table.DataTable(id='orders-datatable', style_table={'overflowX': 'auto'}, style_header={'textAlign':'center','fontWeight': 'bold'}, page_size=10),
        html.Hr(),
        dbc.Container([
            dbc.Row(
                dbc.Col([ html.H4('Top 10 Revenue Drivers', className='text-center'),
                    dcc.Graph(id='top-ten-rev-drivers', config={'displayModeBar': False}, className='card-graph')
                ])
            ),
            html.Hr(),
            dbc.Row([
                dbc.Col([
                    html.H4('Order by Country', className='text-center'),
                    dcc.Graph(id='order-distribution-by-country', config={'displayModeBar': False}, className='card-graph')
                ], md=6),
                dbc.Col([
                    html.H4('Order by Marketplace', className='text-center'),
                    dcc.Graph(id='order-distribution-by-marketplace', config={'displayModeBar': False}, className='card-graph')
                ], md=6)
            ], className='mb-4'),
        ])
    ])
