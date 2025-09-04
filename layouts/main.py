from dash import html
import dash_bootstrap_components as dbc

def main_layout(page_title, content, filters=None):
    return html.Div([
        # Navigation container with collapsible sidebar
        html.Div([
            html.Nav([
                # App title with icon
                html.H2([
                    html.I(className="fas fa-chart-line me-2"),
                    "Meezy App"
                ], className="sidebar-title"),

                # Navigation menu
                dbc.Nav([
                    dbc.NavLink([
                        html.I(className="fas fa-chart-pie me-2"),
                        "Overview"
                    ], href="/overview", active="exact", className="nav-link"),

                    dbc.NavLink([
                        html.I(className="fas fa-calculator me-2"),
                        "Calculator"
                    ], href="/calculator", active="exact", className="nav-link"),

                    dbc.NavLink([
                        html.I(className="fas fa-boxes me-2"),
                        "Inventory"
                    ], href="/inventory", active="exact", className="nav-link"),

                    # Add logout button at the bottom of navigation
                    html.Div([
                        dbc.NavLink([
                            html.I(className="fas fa-sign-out-alt me-2"),
                            "Logout"
                        ], id="logout-button", href="/login", className="nav-link mt-auto")
                    ], className="mt-auto")
                ], vertical=True, pills=True, className="nav-menu d-flex flex-column h-100")
            ], className="nav-menu h-100"),

            # Toggle button with both icons
            html.Div([
                html.I(className="fas fa-chevron-right show-icon"),
                html.I(className="fas fa-chevron-left hide-icon")
            ], className="nav-toggle")
        ], className="nav-container"),

        # Main content area
        html.Div([
            dbc.Container([
                # Header row with title and filters
                dbc.Row([
                    dbc.Col([
                        html.H6([
                            html.I(className="fas fa-tachometer-alt me-2"),
                            page_title
                        ], className="page-title")
                    ], width='auto'),
                    dbc.Col(filters or html.Div(), width=8),
                ], align='center', justify='between', className='filters-row'),

                # Content wrapper
                html.Div([
                    # Grid container for metrics
                    html.Div([
                        content
                    ], className='metrics-grid'),
                ], className='content-wrapper')
            ], fluid=True)
        ], className='main-content')
    ])
