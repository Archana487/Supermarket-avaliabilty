# Supermarket Availability Tracker

A Flask-based web application that helps customers check item availability across multiple supermarket locations before visiting stores.

## Features

- **Search Functionality**: Customers can search for items to see availability across different stores
- **Real-time Updates**: Staff can update item availability with automatic timestamps
- **Human-friendly Time Display**: Shows when items were last updated (e.g., "5 minutes ago")
- **Multi-store Support**: Track the same item across different store locations
- **Clean, Modern UI**: Professional and easy-to-use interface

## Tech Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite3
- **Frontend**: HTML + CSS (Jinja2 templating)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd supermarket-availability
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Access the application**
   - Open your browser and go to: `http://127.0.0.1:5000`

3. **Search for items** (Customer View)
   - Enter an item name (e.g., "milk", "rice", "apples")
   - View availability status across different stores
   - See when each entry was last updated

4. **Update inventory** (Staff View)
   - Click "Staff Update Page" link
   - Enter store name and item name
   - Check/uncheck the "Available" checkbox
   - Submit to update the database

## Database

The application uses SQLite3 with the following schema:

```sql
CREATE TABLE item_updates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    store_name TEXT NOT NULL,
    item_name TEXT NOT NULL,
    available INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL
);
```

The database file (`supermarket.db`) is created automatically on first run.

## Project Structure

```
supermarket-availability/
├── app.py              # Main Flask application
├── schema.sql          # Database schema
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
├── templates/
│   ├── index.html     # Search page
│   └── update.html    # Staff update page
└── supermarket.db     # SQLite database (auto-generated)
```

## Future Enhancements

- User authentication for staff members
- Analytics dashboard showing trending items
- Email notifications for stock alerts
- RESTful API for mobile apps
- Bulk CSV import for inventory
- Store location information

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
