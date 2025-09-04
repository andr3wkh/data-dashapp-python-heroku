import os
import psycopg2
import pandas as pd
from dotenv import load_dotenv

from dash import callback, Output, Input, State, no_update
from dash.exceptions import PreventUpdate

from auth.auth import verify_credentials
from data import orders_df, refunds_df, inventory_df

load_dotenv()

@callback(
    Output('session-store', 'data'),
    Output('login-error', 'children'),
    Output('redirect-login', 'pathname'),
    Output('filtered-dfs', 'data'),
    Input('login-button', 'n_clicks'),
    State('username', 'value'),
    State('password', 'value'),
    prevent_initial_call=True
)
def login_submit(n_clicks, username, password):
    if not username or not password:
        return {}, 'Please enter username and password', no_update, no_update

    db_url = os.getenv("DATABASE_URL")
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    with psycopg2.connect(db_url) as conn:
        cur = conn.cursor()
        cur.execute('SELECT vendor_name FROM users WHERE "user" = %s', (username,))
        result = cur.fetchone()

    if not result:
        raise PreventUpdate

    vendor_name = result[0]

    filtered_orders = orders_df[orders_df['Line: Vendor'] == vendor_name]
    filtered_refunds = refunds_df[refunds_df['Line: Vendor'] == vendor_name]
    filtered_inventory = inventory_df[inventory_df['Vendor'] == vendor_name]

    filtered_data = {
        'orders': filtered_orders.to_json(date_format='iso', orient='split'),
        'refunds': filtered_refunds.to_json(date_format='iso', orient='split'),
        'inventory': filtered_inventory.to_json(date_format='iso', orient='split')
    }

    if verify_credentials(username, password):
        return {'authenticated': True, 'user': username}, '', '/overview', filtered_data

    return {}, 'Invalid username or password', no_update, no_update
