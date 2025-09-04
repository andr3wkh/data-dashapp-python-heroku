from data import orders_df, inventory_df, refunds_df

#function to filter all data sources from data.py by vendor

def filter_dfs_by_vendor(vendor):
    return {
        'orders': orders_df[orders_df['Line: Vendor'] == vendor],
        'inventory': inventory_df[inventory_df['Vendor'] == vendor],
        'refunds': refunds_df[refunds_df['Line: Vendor'] == vendor],
    }

## when filtering by searching text : df[df['Tags'].str.contains(vendor, case=False, na=False)]
