from io import StringIO
from dash import callback, Output, Input, State
from dash.exceptions import PreventUpdate
import plotly.express as px
import pandas as pd
from data import df_clean_metrics, group_orders, get_df_display

@callback(
    Output('f-filtered-dfs', 'data'),
    Output('country-slicer', 'options'),
    Output('country-slicer', 'value'),
    Output('marketplace-slicer', 'options'),
    Output('marketplace-slicer', 'value'),
    Input('filtered-dfs', 'data'),
    Input('country-slicer', 'value'),
    Input('marketplace-slicer', 'value'),
    Input('date-picker-range', 'start_date'),
    Input('date-picker-range', 'end_date'),
    prevent_initial_call=True
)
def all_filter(data, selected_countries, selected_marketplaces, start_date, end_date):
    if not data:
        return {}, [], [], [], []

    try:
        vendor_df = pd.read_json(StringIO(data['orders']), orient='split')

        # Convert the 'Created At' column to datetime if it's not already
        vendor_df['Created At'] = pd.to_datetime(vendor_df['Created At'], errors='coerce')

        # Get unique values for filters
        countries = sorted(vendor_df['Shipping: Country'].dropna().unique().tolist())
        marketplaces = sorted(vendor_df['Marketplace'].dropna().unique().tolist())

        # Set default selections if none provided
        selected_countries = selected_countries or countries
        selected_marketplaces = selected_marketplaces or marketplaces

        # Apply filters
        mask = (
            vendor_df['Shipping: Country'].isin(selected_countries) &
            vendor_df['Marketplace'].isin(selected_marketplaces) &
            (vendor_df['Created At'] >= pd.to_datetime(start_date)) &
            (vendor_df['Created At'] <= pd.to_datetime(end_date))
        )
        filtered_df = vendor_df[mask]

        # Return JSON formatted data and filter options
        return {
            'orders': filtered_df.to_json(date_format='iso', orient='split')
        }, [{'label': c, 'value': c} for c in countries], \
           selected_countries, \
           [{'label': m, 'value': m} for m in marketplaces], \
           selected_marketplaces

    except Exception as e:
        print(f"Error in filter callback: {str(e)}")
        return {}, [], [], [], []


@callback(
    Output('orders-datatable', 'data'),
    Output('revenue-per-product', 'figure'),
    Output('area-chart-orders-by-marketplace', 'figure'),
    Output('order-distribution-by-country', 'figure'),
    Output('top-ten-rev-drivers', 'figure'),
    Output('order-distribution-by-marketplace', 'figure'),
    Output('gross-revenue', 'children'),
    Output('order-count', 'children'),
    Output('item-count', 'children'),
    Output('avg-order-value', 'children'),
    Output('net-revenue', 'children'),
    Output('net-revenue-percent', 'children'),
    Input('f-filtered-dfs', 'data'),
    State('url', 'pathname'),
    prevent_initial_call=True
)
def update_visuals(data, pathname):
    if not data or pathname!= '/overview':
        return ([],
            px.bar(title="No Data"),
            px.area(title="No Data"),
            px.pie(title="No Data"),
            px.bar(title="No Data"),
            px.pie(title="No Data"),
            *["0"] * 6
        )
##id-datatable
    df = pd.read_json(StringIO(data['orders']), orient='split')
    df_display = get_df_display(df)

    total_revenue_str, order_count, product_count, avg_order_value_str, net_revenue_str, net_revenue_percentage_str = df_clean_metrics(df)
    grouped_df_orders_per_marketplace = group_orders(df,by='marketplace')
    grouped_df_orders_per_country = group_orders(df,by='country')
    grouped_df_per_product = group_orders(df,by='product')
    grouped_df_per_daily_product = group_orders(df,by='product-day')

##id=revenue-per-product
    fig_bar_rev_products = px.bar(grouped_df_per_daily_product,x='Creation Date',y='Line: Price', barmode='stack',color='Product title')
    fig_bar_rev_products.update_layout(showlegend=False,xaxis_title="",yaxis_title="",xaxis=dict(type='date',tickformat='%b %d\n%Y',dtick='D1'))
##id=area-chart-orders-by-marketplace
    fig_area = px.area(grouped_df_orders_per_marketplace,x='Creation Date',y='Order Count',color='Marketplace')
    fig_area.update_layout(showlegend=True,xaxis_title="",yaxis_title="",xaxis=dict(type='date',tickformat='%b %d\n%Y',dtick='D1'))
##id=order-distribution-by-country
    fig_pie_country = px.pie(grouped_df_orders_per_country,names='Shipping: Country',values='Order Count',hole=0.5)
    fig_pie_country.update_layout(showlegend=True,margin=dict(t=40, b=20, l=20, r=40))
##id=top-ten-rev-drivers
    fig_bar_rev_drivers = px.bar(grouped_df_per_product,x='Total Revenue',y='Product title',orientation='h')
    fig_bar_rev_drivers.update_layout(yaxis={'categoryorder':'total ascending'},xaxis_title="",yaxis_title="",showlegend=False)
##id=order-distribution-by-marketplace
    fig_pie_marketplace = px.pie(grouped_df_orders_per_marketplace,names='Marketplace',values='Order Count')
    fig_pie_marketplace.update_layout(showlegend=True,margin=dict(t=40, b=20, l=20, r=40))

    return (
        df_display.to_dict('records'),
        fig_bar_rev_products,
        fig_area,
        fig_pie_country,
        fig_bar_rev_drivers,
        fig_pie_marketplace,
        total_revenue_str,
        order_count,
        product_count,
        avg_order_value_str,
        net_revenue_str,
        net_revenue_percentage_str
    )
