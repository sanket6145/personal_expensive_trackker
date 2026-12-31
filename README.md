# 💰 Personal Expense Tracker & Analytics

A Python-based expense management and analytics application built using **Python, SQLite, Pandas, Matplotlib, Streamlit, and Docker**.

This application allows users to manage daily expenses, perform CRUD operations, analyze spending patterns, and visualize financial data through an interactive dashboard.

## 🚀 Features

- **Add Expenses:** Record daily expenses with title, amount, category, date, and description.
- **View Expenses:** Display all stored expense records.
- **Update Expenses:** Modify existing expense details.
- **Delete Expenses:** Remove unwanted expense records.
- **Expense Analytics:** Calculate total and average expenses.
- **Category Analysis:** Analyze spending across different categories.
- **Monthly Analysis:** Track monthly spending trends.
- **Data Visualization:** Generate bar charts, pie charts, and line charts.
- **SQLite Integration:** Store expense records in a database.
- **Docker Support:** Run the application inside a Docker container.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| OOP | Code organization |
| SQLite | Database management |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| Docker | Containerization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
personal_expense_tracker/
│
├── app.py
├── database.py
├── expense.py
├── analysis.py
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
│
└── data/
    └── expenses.db
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Directory

```bash
cd personal_expense_tracker
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

## 🐳 Run Using Docker

### 1. Build Docker Image

```bash
docker build -t personal-expense-tracker .
```

### 2. Run Docker Container

```bash
docker run -d \
  --name expense-tracker \
  -p 8501:8501 \
  -v expense_data:/app/data \
  personal-expense-tracker
```

### 3. Access Application

```text
http://localhost:8501
```

### 4. Docker Commands

```bash
docker ps
docker images
docker logs expense-tracker
docker stop expense-tracker
docker start expense-tracker
```

## 📊 Analytics & Insights

The application provides the following financial insights:

- Total Expenses
- Average Expense
- Highest Individual Expense
- Highest Spending Category
- Category-wise Expense Distribution
- Monthly Spending Trends

## 🧠 Python Concepts Implemented

- Functions and Modules
- Object-Oriented Programming
- Classes and Objects
- Data Validation
- Database Connectivity
- CRUD Operations
- Pandas DataFrames
- Data Aggregation
- Data Visualization
- Modular Programming

## 🔮 Future Improvements

- User Authentication
- Expense Filtering by Date
- CSV and Excel Export
- Monthly Budget Tracking
- Budget Limit Notifications
- Advanced Financial Analytics
- Unit Testing using Pytest
- Cloud Deployment

## 👨‍💻 Author

**Sanket Yele**

Aspiring Python Developer | Data Scientist | AI/ML Enthusiast

---

⭐ If you find this project useful, consider giving it a star!

**Note:** This project is developed for learning and demonstrating Python development, database integration, data analytics, and Docker fundamentals.
