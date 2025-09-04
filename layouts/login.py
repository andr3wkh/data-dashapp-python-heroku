from dash import html, dcc
import dash_bootstrap_components as dbc

def login_layout():
    return dbc.Container([
        # Logo above the login card
        html.Div([
            html.Img(
                src='/assets/meezy-logo.png',
                className='login-logo'
            )
        ], className='logo-container'),

        # Login card
        html.Div([
            dcc.Input(
                id='username',
                type='text',
                placeholder='Username',
                className='login-input'
            ),
            dcc.Input(
                id='password',
                type='password',
                placeholder='Password',
                className='login-input'
            ),
            html.Button(
                'Login', 
                id='login-button',
                className='login-button'
            ),
            html.Div(
                id='login-error',
                className='login-error'
            ),
        ], className='login-card'),
    ],
    fluid=True,
    className='login-container')
