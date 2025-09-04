import pandas as pd


# data src & cleaning
orders_df = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSotXpV9tD3lOJJObSnXGlSedajvb-uHOY5ZlVmpZRXW_UHfOgwDZNaOaJtsDUDuZ9KinXLLDMzpilM/pub?gid=1919696510&single=true&output=csv')
refunds_df = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSotXpV9tD3lOJJObSnXGlSedajvb-uHOY5ZlVmpZRXW_UHfOgwDZNaOaJtsDUDuZ9KinXLLDMzpilM/pub?gid=3315643&single=true&output=csv')
inventory_df = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSotXpV9tD3lOJJObSnXGlSedajvb-uHOY5ZlVmpZRXW_UHfOgwDZNaOaJtsDUDuZ9KinXLLDMzpilM/pub?gid=1603569785&single=true&output=csv')

orders_df['Created At'] = pd.to_datetime(orders_df['Created At'], errors='coerce')
orders_df['Creation Date'] = orders_df['Created At'].dt.normalize()
orders_df['Closed At'] = pd.to_datetime(orders_df['Closed At'], errors='coerce')
refunds_df['Refund: Created At'] = pd.to_datetime(refunds_df['Refund: Created At'], errors='coerce')
orders_df['Creation Date'] = orders_df['Created At'].dt.normalize()
orders_df['Gross revenue'] = orders_df['Gross revenue'].replace({'€':"",",":""}, regex=True).astype(float)
orders_df['Net revenue'] = orders_df['Net revenue'].replace({'€':"",",":""}, regex=True).astype(float)
orders_df['Meezy Comission Fee'] = orders_df['Meezy Comission Fee'].replace({'€':"",",":""}, regex=True).astype(float)
orders_df['Marketplace commission fee'] = orders_df['Marketplace commission fee'].replace({'€':"",",":""}, regex=True).astype(float)
orders_df['VAT amount'] = orders_df['VAT amount'].replace({'€':"",",":""}, regex=True).astype(float)


#data manui code
def df_clean_metrics(clean_df):

    df_unique = clean_df.drop_duplicates(subset='Name')
    total_revenue = df_unique['Gross revenue'].sum()
    total_revenue_str = f"{total_revenue:.2f} €"
    order_count = clean_df['Name'].nunique()
    product_count = clean_df['Line: SKU'].count()
    avg_order_value = df_unique['Gross revenue'].mean()
    avg_order_value_str = f"{avg_order_value:.2f} €"
    net_revenue = df_unique['Net revenue'].sum()
    net_revenue_str = f"{net_revenue:.2f} €"
    net_revenue_percentage = (net_revenue / total_revenue) * 100
    net_revenue_percentage_str = f"{net_revenue_percentage:.2f}%"

    return total_revenue_str, order_count, product_count, avg_order_value_str, net_revenue_str, net_revenue_percentage_str

def other_df_clean_metrics(df):
    # Create a copy of the DataFrame first
    df_unique = df.drop_duplicates(subset='Name').copy()

    # Use .loc for column assignments
    columns_to_clean = [
        'VAT amount',
        'Gross revenue',
        'Marketplace commission fee',
        'Meezy Comission Fee',
        'Net revenue'
    ]

    for column in columns_to_clean:
        df_unique.loc[:, column] = (
            df_unique[column]
            .astype(str)
            .replace({'€': "", ',': ""}, regex=True)
            .astype(float)
        )

    # Calculate totals after cleaning
    total_revenue = df_unique['Gross revenue'].sum()
    total_vat = df_unique['VAT amount'].sum()
    total_mp_commi = df_unique['Marketplace commission fee'].sum()
    meezy_fee = df_unique['Meezy Comission Fee'].sum()
    net_revenue = df_unique['Net revenue'].sum()

    # Format to strings
    total_revenue_str = f"{total_revenue:.2f} €"
    total_vat_str = f"{total_vat:.2f} €"
    total_mp_commi_str = f"{total_mp_commi:.2f} €"
    meezy_fee_str = f"{meezy_fee:.2f} €"
    net_revenue_str = f"{net_revenue:.2f} €"

    return total_revenue_str, total_vat_str, total_mp_commi_str, meezy_fee_str, net_revenue_str

def other_other_df_clean_metrics(df):
    df_unique = df.drop_duplicates(subset='Name')

    # Clean refund amount
    df_unique['Refund: Total amount'] = df_unique['Refund: Total amount'].astype(str).replace({'€':"",",":""}, regex=True).astype(float)
    total_refund = df_unique['Refund: Total amount'].sum()
    total_refund_str = f"{total_refund:.2f} €"

    # Clean and sum refund costs
    columns_to_sum = [
        'Refund: Meezy Comission Fee',
        'Refund: Meezy commission rate',
        'Refund: Marketplace commission fee',
        'Refund: Marketplace commission rate',
        'Refund: VAT rate',
        'Refund: VAT amount',
        'Refund: Total amount'
    ]

    # Clean each column before summing
    for col in columns_to_sum:
        if col in df_unique.columns:
            df_unique[col] = df_unique[col].astype(str).replace({'€':"",",":""}, regex=True).astype(float)

    # Filter existing columns and calculate sum
    available_columns = [col for col in columns_to_sum if col in df_unique.columns]
    refunds_total_cost = df_unique[available_columns].sum().sum()  # Sum across all columns then all rows
    refunds_total_cost_str = f"{refunds_total_cost:.2f} €"

    return total_refund_str, refunds_total_cost_str


def group_orders(grouped_df, by="marketplace"):

    if by == "marketplace":
        grouped_df['Creation Date'] = pd.to_datetime(grouped_df['Creation Date'])
        grouped_df = grouped_df.sort_values('Creation Date')
        grouped_df_orders_per_marketplace = grouped_df.groupby(['Creation Date', 'Marketplace'])['Name'].nunique().reset_index()
        grouped_df_orders_per_marketplace.rename(columns={'Name': 'Order Count'}, inplace=True)
        grouped_df_orders_per_marketplace = grouped_df_orders_per_marketplace.sort_values('Creation Date')

        return grouped_df_orders_per_marketplace
    elif by == "country":
        grouped_df_orders_per_country = grouped_df.groupby('Shipping: Country')['Name'].nunique().reset_index()
        grouped_df_orders_per_country.rename(columns={'Name': 'Order Count'}, inplace=True)
        return grouped_df_orders_per_country
    elif by == "product":
        grouped_df_per_product = grouped_df.groupby('Product title')['Line: Price'].sum().reset_index()
        grouped_df_per_product = grouped_df_per_product.rename(columns={'Line: Price': 'Total Revenue'})
        grouped_df_per_product = grouped_df_per_product.sort_values(by='Total Revenue', ascending=False)
        return grouped_df_per_product
    elif by == "product-day":
        grouped_df['Creation Date'] = pd.to_datetime(grouped_df['Creation Date'])
        grouped_df = grouped_df.sort_values('Creation Date')
        grouped_df_per_daily_product = grouped_df.groupby(['Product title', 'Creation Date'])['Line: Price'].sum().reset_index()
        grouped_df_per_daily_product = grouped_df_per_daily_product.sort_values('Creation Date')
        return grouped_df_per_daily_product

def get_df_display(df_display):
    df_display['Total Revenue'] = df_display['Line: Quantity'] * df_display['Line: Price']
    df_display['Total Revenue'] = df_display['Total Revenue'].apply(lambda x: f"{x:.2f} €")
    return df_display[['Created At','MP order ID','Product title','Line: SKU','Line: Quantity','Total Revenue','Shipping: Country','Marketplace','Order Fulfillment Status']]

def get_df_costs_display(df_display):
    df_display['Total Revenue'] = df_display['Line: Quantity'] * df_display['Line: Price']
    df_display['Total Revenue'] = df_display['Total Revenue'].apply(lambda x: f"{x:.2f} €")
    df_display['Marketplace commission fee'] = df_display['Marketplace commission fee'].apply(lambda x: f"{float(x):.2f} €")
    df_display['VAT amount'] = df_display['VAT amount'].apply(lambda x: f"{x:.2f} €")
    df_display['Net revenue'] = df_display['Net revenue'].apply(lambda x: f"{x:.2f} €")
    return df_display[['Closed At','MP order ID','Shipping: Country','Line: SKU','Line: Quantity','Total Revenue','VAT amount','Marketplace commission fee','Net revenue']]

def get_df_refunds_display(df_display):
    return df_display[['Refund: Created At','MP order ID','Shipping: Country','Marketplace','Line: Variant SKU','Line: Quantity','Refund: Total amount']]

def get_inv_df_display(df):
    return df[['Title','Variant Barcode','Variant SKU','Variant Inventory Qty']]

def inv_df_clean_metrics(df):
    total_inventory_quantity = df['Variant Inventory Qty'].sum()
    products_in_stock = df[df['Variant Inventory Qty'] > 0]['Variant Barcode'].nunique()
    total_products = df['Variant Barcode'].nunique()
    products_out_of_stock = df[df['Variant Inventory Qty'] == 0]['Variant Barcode'].nunique()
    return total_inventory_quantity, products_in_stock, total_products, products_out_of_stock
print()
