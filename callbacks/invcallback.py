from io import StringIO
from dash import callback, Output, Input, State
from dash.exceptions import PreventUpdate
import plotly.graph_objects as go
import pandas as pd
from data import get_inv_df_display,inv_df_clean_metrics

@callback(
    Output('inv-filtered-dfs', 'data'),
    Input('submit-sku', 'n_clicks'),
    State('filtered-dfs', 'data'),
    State('sku-search', 'value'),
    prevent_initial_call=False
)
def submit_sku(n_clicks, data, sku):
    if not data:
        raise PreventUpdate

    inv_df = pd.read_json(StringIO(data['inventory']), orient='split')

    if sku:
        df = inv_df[inv_df['Variant SKU'] == sku]
    else:
        df = inv_df

    return {'inventory': df.to_json(date_format='iso', orient='split')}


@callback(
    Output('invtable', 'data'),
    Output('product-availability-gauge', 'figure'),
    Output('total-inventory-qty', 'children'),
    Output('total-products', 'children'),
    Output('products-in-stock', 'children'),
    Output('products-out-stock', 'children'),
    Input('inv-filtered-dfs', 'data'),
    State('url', 'pathname'),
    prevent_initial_call=True
)
def update_inv_page(data, pathname):
    if not data:
        raise PreventUpdate

    df = pd.read_json(StringIO(data['inventory']), orient='split')
    df_display = get_inv_df_display(df)

    total_inventory_quantity, products_in_stock, total_products, products_out_of_stock = inv_df_clean_metrics(df)

    availability_percent = round((products_in_stock / total_products) * 100, 2) if total_products else 0

    fig = go.Figure(go.Indicator(mode="gauge+number",value=availability_percent, number={'suffix': '%'}, title={'text': "Product availability:"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#f8b400"},
            'steps': [
                {'range': [0, 40], 'color': '#fcd67d'},
                {'range': [40, 70], 'color': '#fde6a2'},
                {'range': [70, 100], 'color': '#fef5d0'}
            ],
        }
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=300,
        margin=dict(l=30, r=30, t=30, b=0)
    )

    return(
        df_display.to_dict('records'),
        fig,
        total_inventory_quantity,
        total_products,
        products_in_stock,
        products_out_of_stock
    )
