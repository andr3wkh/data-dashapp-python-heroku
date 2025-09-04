from datetime import date
from dash import dcc, html

def get_date_filter():
    return html.Div([
        dcc.DatePickerRange(
            id='date-picker-range',
            min_date_allowed=date(2020, 1, 1),
            max_date_allowed=date(2030, 1, 1),
            start_date=date(2025, 1, 1),
            end_date=date(2025, 1, 15)
        )
    ], className='dashboard-slicers')

def get_marketplace_filter():
    return html.Div([
        dcc.Dropdown(id='marketplace-slicer', multi=True)
    ], className='dashboard-slicers')

def get_country_filter():
    return html.Div([
        dcc.Dropdown(id='country-slicer', multi=True)
    ], className='dashboard-slicers')

def get_country_date_filters():
    return html.Div([
        get_country_filter(),
        get_date_filter()
    ], className='dashboard-slicers')

def get_country_date_marketplace_filters():
    return html.Div([
        get_country_date_filters(),
        get_marketplace_filter()
    ], className='dashboard-slicers')

def get_sku_filter():
    return html.Div([
        dcc.Input(id='sku-search', placeholder='Enter SKU', type='text'),
        html.Button('Submit', id='submit-sku', n_clicks=0)
    ], className='dashboard-slicers')
