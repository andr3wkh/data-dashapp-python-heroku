from io import StringIO
from dash import callback, Output, Input, State
from dash.exceptions import PreventUpdate
import plotly.express as px
import pandas as pd
from data import get_df_costs_display, get_df_refunds_display, df_clean_metrics, other_df_clean_metrics, other_other_df_clean_metrics

@callback(
    Output('calc-filtered-dfs', 'data'),
    Input('filtered-dfs', 'data'),
    Input('date-picker-range', 'start_date'),
    Input('date-picker-range', 'end_date'),
    prevent_initial_call=True
)
def all_filter_clac(data, start_date, end_date):
    if not data:
        return {}

    try:
        orders_df = pd.read_json(StringIO(data['orders']), orient='split')
        returns_df = pd.read_json(StringIO(data['refunds']), orient='split')

        orders_df['Created At'] = pd.to_datetime(orders_df['Created At'], errors='coerce')
        returns_df['Created At'] = pd.to_datetime(returns_df['Created At'], errors='coerce')

        orders_df = orders_df[
        (orders_df['Created At'] >= pd.to_datetime(start_date)) &
        (orders_df['Created At'] <= pd.to_datetime(end_date))
        ]

        returns_df = returns_df[
            (returns_df['Created At'] >= pd.to_datetime(start_date)) &
            (returns_df['Created At'] <= pd.to_datetime(end_date))
        ]

        r_filtered_dfs = {
            'orders': orders_df.to_json(date_format='iso', orient='split'),
            'refunds': returns_df.to_json(date_format='iso', orient='split'),
        }

        return r_filtered_dfs

    except Exception:
        raise PreventUpdate



@callback(
    Output('orders-datatable-calc', 'data'),
    Output('refunds-datatable-calc','data'),
    Output('gross-revenue-calc','children'),
    Output('vat-calc','children'),
    Output('mp-fees-calc','children'),
    Output('meezy-fee','children'),
    Output('net-revenue-calc','children'),
    Output('gross-refund-calc','children'),
    Output('refunded-costs-calc','children'),
    Output('payout-calc','children'),
    Input('calc-filtered-dfs', 'data'),
    State('url', 'pathname'),
    prevent_initial_call=True
)
def update_visuals_calc(data, pathname):
    if not data or pathname!= '/calculator':
        return(
            [], [], *['0'] *8
        )
    ordersdf = pd.read_json(StringIO(data['orders']), orient='split')
    refundsdf = pd.read_json(StringIO(data['refunds']), orient='split')

    ordersdf_display = get_df_costs_display(ordersdf)
    refundsdf_display = get_df_refunds_display(refundsdf)

    total_revenue_str, total_vat_str, total_mp_commi_str, meezy_fee_str, net_revenue_str = other_df_clean_metrics(ordersdf)
    total_refund_str, refunds_total_cost_str = other_other_df_clean_metrics(refundsdf)

    def extract_number(value_str):
        return float(value_str.replace('€', '').strip())


    total_cost = (
        extract_number(total_vat_str) +
        extract_number(total_mp_commi_str) +
        extract_number(meezy_fee_str) +
        extract_number(total_refund_str) +
        extract_number(refunds_total_cost_str)
        )

        # Calculate payout
    payout = extract_number(total_revenue_str) - total_cost
    payout_str = f"{payout:.2f} €"

    return (
        ordersdf_display.to_dict('records'),
        refundsdf_display.to_dict('records'),
        total_revenue_str,
        total_vat_str,
        total_mp_commi_str,
        meezy_fee_str,
        net_revenue_str,
        total_refund_str,
        refunds_total_cost_str,
        payout_str
    )
