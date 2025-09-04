# Dashboard Application Documentation

## Overview
A multi-page dashboard application built with Dash, featuring authentication, multiple views, and data filtering capabilities.

## Technical Stack
- Python 3.11+
- Dash & Dash Bootstrap Components
- PostgreSQL Database
- Gunicorn (Production Server)

## Project Structure
```
dashboardapp/
│
├── app.py                 # Main application file
├── config/               
│   └── settings.py        # Configuration and environment settings
├── components/
│   └── filters.py        # Reusable filter components
├── layouts/
│   ├── login.py          # Login page layout
│   ├── main.py           # Main layout template
│   ├── dashboard.py      # Dashboard view
│   ├── calculator.py     # Calculator view
│   └── inventory.py      # Inventory view
├── auth/
│   └── auth.py           # Authentication logic
├── callbacks/
│   ├── login.py          # Login callbacks
│   ├── dashboardcallback.py
│   ├── calcallback.py
│   └── invcallback.py
└── db/                   # Database utilities
```

## Features
1. **Authentication System**
   - Secure login functionality
   - Session management
   - PostgreSQL user storage

2. **Multiple Views**
   - Dashboard Overview
   - Payment Calculator
   - Inventory Management
   - Maintenance Mode

3. **Data Filtering**
   - Country filters
   - Date range selection
   - Marketplace filters
   - SKU filters

## Environment Setup
1. Create a `.env` file:
```
DATABASE_URL=postgresql://[your-db-url]
MAINTENANCE_MODE=False
SECRET_KEY=[your-secret-key]
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application
### Development
```bash
python app.py
```
The application will be available at `http://localhost:8050`

### Production
```bash
gunicorn app:server
```

## Security Features
- Mobile access restriction
- Session-based authentication
- PostgreSQL password hashing
- Environment variable configuration

## Maintenance Mode
- Set `MAINTENANCE_MODE=True` in `.env` to enable
- Redirects all traffic to maintenance page
- Useful for updates and maintenance

## Database Schema
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    user VARCHAR(100) UNIQUE NOT NULL,
    pwhash VARCHAR(200) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Deployment
1. Ensure Procfile exists:
```
web: gunicorn app:server
```

2. Set Heroku environment variables:
```bash
heroku config:set DATABASE_URL=[your-postgresql-url]
heroku config:set MAINTENANCE_MODE=False
```

## Contributing
1. Fork the repository
2. Create feature branch
3. Submit pull request

## Troubleshooting
- Check database connection
- Verify environment variables
- Review application logs
- Ensure PostgreSQL service is running

## Version
Current Version: v.01

## Contact
For support, contact the administrator.