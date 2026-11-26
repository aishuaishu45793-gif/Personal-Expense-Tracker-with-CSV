# 💰 Personal Expense Tracker with CSV

## 📌 Project Overview

The **Personal Expense Tracker with CSV** is a Python-based command-line application that helps users record, manage, filter, and analyze their daily expenses.

The application stores expense records in a CSV file, allowing users to maintain their expense history even after closing and restarting the program.

This project was developed as part of a Python Programming Internship Task.

## ✨ Features

- **Add Expenses:** Record expenses with date, category, description, and amount.
- **View Expenses:** Display all saved expense records in a formatted table.
- **Filter by Category:** Search expenses using categories such as Food, Travel, Shopping, Bills, Study, and Fun.
- **Filter by Month:** Find expenses using the `YYYY-MM` format.
- **Category-wise Summary:** Calculate total spending for each category.
- **Grand Total:** Display the total amount spent.
- **Biggest Expense:** Identify the highest single expense.
- **Input Validation:** Validate dates and amounts.
- **CSV Storage:** Automatically save expense records in a CSV file.
- **Data Persistence:** Keep saved expenses available after restarting the application.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- Datetime Module
- OS Module

## 📂 Project Structure

```text
Personal-Expense-Tracker-with-CSV/
│
├── main.py
├── expenses.csv
└── README.md
```

## ⚙️ Requirements

- Python 3.10 or newer
- Visual Studio Code or any Python-supported editor
- Git (optional, for GitHub)

No external Python libraries are required.

## 🚀 Installation and Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/aishuaishu45793-gif/Personal-Expense-Tracker-with-CSV.git
```

**Step 2: Navigate to the project directory**

```bash
cd Personal-Expense-Tracker-with-CSV
```

**Step 3: Run the application**

```bash
python main.py
```

## ▶️ Application Menu

After running the program, the following menu appears:

```text
======================================
       PERSONAL EXPENSE TRACKER
======================================

--------------- MENU ----------------
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit
-------------------------------------
Enter your choice (1-5):
```

## 📊 Sample CSV Data

The `expenses.csv` file stores expense records in the following format:

```csv
date,category,description,amount
2026-10-01,Food,Lunch,120.00
2026-10-02,Travel,Bus Ticket,50.00
2026-10-03,Shopping,Notebook,80.00
2026-10-05,Bills,Electricity,450.00
2026-11-01,Travel,Auto Fare,100.00
2026-11-03,Food,Breakfast,60.00
```

## 📚 What I Learned

Through this project, I gained practical experience in:

- Reading and writing CSV files using Python.
- Working with Python dictionaries and lists.
- Implementing functions and menu-driven programs.
- Validating dates and numerical inputs.
- Filtering records based on user input.
- Calculating totals using dictionaries.
- Handling persistent data storage.
- Using Git and GitHub for project management.

## 🔮 Future Improvements

- Add a graphical user interface (GUI).
- Generate monthly expense reports.
- Display expense charts and graphs.
- Add budget limits and spending alerts.
- Export expense summaries to PDF or Excel.

## 👩‍💻 Author

**Arpitha**

GitHub: https://github.com/aishuaishu45793-gif

## 📌 GitHub Repository

[Personal Expense Tracker with CSV](https://github.com/aishuaishu45793-gif/Personal-Expense-Tracker-with-CSV)
