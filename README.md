# PennyWise 💚
### Personal Expense Tracker & Financial Management

PennyWise is a web-based personal finance management application built with Python and Flask. It helps users record income and expenses, organise transactions, and monitor their financial activity through a personalised dashboard.

## 🎯 Project Objective

To develop a simple, secure and user-friendly financial management platform that helps users understand and manage their everyday finances.

## ✨ Features

- User registration and login
- Secure password hashing
- Personalised financial dashboard
- Income and expense tracking
- Transaction categorisation
- Automatic balance calculation
- Financial summaries for total income and expenses
- Transaction history
- Delete transactions
- Database constraints and input validation

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Flask-SQLAlchemy | Database ORM |
| Flask-Login | User authentication |
| Flask-WTF | CSRF protection |
| Flask-Migrate | Database migrations |
| Alembic | Database schema migrations |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
Money tracker/
│
├── app/
│   ├── auth/
│   │   └── __init__.py
│   │
│   ├── static/
│   │   ├── script.js
│   │   └── style.css
│   │
│   ├── templates/
│   │   ├── dashboard.html
│   │   ├── index.html
│   │   ├── login.html
│   │   └── register.html
│   │
│   ├── transactions/
│   │   └── __init__.py
│   │
│   ├── __init__.py
│   ├── extensions.py
│   └── models.py
│
├── migrations/
│   ├── versions/
│   └── ...
│
├── instance/
│   └── pennywise.db
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd "Money tracker"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Add:

```env
SECRET_KEY=your-secret-key
```

Replace the placeholder with a securely generated secret key. Never share or commit your actual `.env` file.

### 6. Initialise