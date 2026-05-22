# Personal Finance Dashboard

A full-stack web application for tracking income, expenses, and savings with visual analytics.

## 🎯 Features

- **User Authentication** - Secure sign up and login
- **Dashboard** - Overview of income, expenses, and savings
- **Transaction Management** - Add, edit, and delete transactions
- **Category Analysis** - Spending breakdown by category
- **Budget Tracking** - Monthly budget management
- **Data Visualization** - Interactive charts and graphs
- **Responsive Design** - Works on desktop and mobile

## 🛠️ Tech Stack

### Backend
- **Framework:** FastAPI
- **Database:** MongoDB
- **Authentication:** JWT (JSON Web Tokens)
- **ORM:** Motor (async MongoDB driver)
- **Python:** 3.9+

### Frontend
- **Framework:** React.js
- **UI Library:** Tailwind CSS
- **State Management:** Context API
- **Charts:** Recharts
- **HTTP Client:** Axios

## 📋 Prerequisites

- Python 3.9+
- Node.js 14+
- MongoDB (local or Atlas cloud)
- npm or yarn

## 🚀 Quick Start

### Backend Setup

```bash
# Clone repository
git clone https://github.com/alhassanalidupep-art/fintech-personal-finance-dashboard.git
cd fintech-personal-finance-dashboard/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Update .env with your MongoDB connection string
# MONGODB_URL=mongodb://localhost:27017/finance_dashboard
# SECRET_KEY=your_secret_key_here

# Run server
uvicorn main:app --reload
```

Server runs on `http://localhost:8000`

### Frontend Setup

```bash
cd fintech-personal-finance-dashboard/frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Update .env with backend URL
# REACT_APP_API_URL=http://localhost:8000

# Run development server
npm start
```

Frontend runs on `http://localhost:3000`

## 📁 Project Structure

```
fintech-personal-finance-dashboard/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── middleware/
│   │   ├── schemas/
│   │   └── database.py
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── config.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── .env.example
└── .gitignore
