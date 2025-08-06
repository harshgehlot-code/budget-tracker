# 💰 Budget Tracker

A comprehensive command-line budget tracking application built with Python that helps you manage your personal finances by tracking income and expenses.

## ✨ Features

### 📊 Core Functionality
- **Add Transactions**: Record income and expenses with amount, category, and optional notes
- **List All Transactions**: View all your financial records in a clean, organized format
- **Filter Transactions**: Filter by transaction type (income/expense) or category
- **Financial Summary**: Get insights into your total income, expenses, and net balance
- **Persistent Storage**: All data is automatically saved to and loaded from `transactions.txt`

### 🛠️ Technical Features
- **Object-Oriented Design**: Clean, modular code with two main classes
- **Input Validation**: Robust error handling for invalid inputs
- **CSV File Storage**: Data stored in a readable CSV format
- **Interactive CLI**: User-friendly command-line interface with clear menus

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

### Installation
1. Clone or download this repository
2. Navigate to the project directory
3. Run the application:
   ```bash
   python budget_tracker.py
   ```

## 📖 Usage Guide

### Main Menu
The application presents a clean menu with 5 options:

```
==================================================
💰 BUDGET TRACKER
==================================================
1. Add Transaction
2. List All Transactions
3. Filter Transactions
4. View Summary
5. Exit
--------------------------------------------------
```

### 1. Adding Transactions
- Choose between **Income** or **Expense**
- Enter the **amount** (must be greater than 0)
- Specify a **category** (e.g., "Salary", "Groceries", "Entertainment")
- Add optional **notes** for additional context
- Transaction is automatically saved with timestamp

### 2. Listing Transactions
- View all transactions in a tabular format
- Shows date, type, amount, category, and notes
- Displays transaction count

### 3. Filtering Transactions
Two filtering options available:
- **By Type**: Show only income or expense transactions
- **By Category**: Select from existing categories to filter

### 4. Financial Summary
Get a comprehensive overview:
- Total Income
- Total Expenses
- Net Balance
- Financial status indicator (green/red/even)

## 📁 File Structure

```
Budget_Tracker/
├── budget_tracker.py      # Main application file
├── transactions.txt       # Data storage file (created automatically)
└── README.md             # This file
```

## 🏗️ Architecture

### Classes

#### Transaction Class
- Represents individual financial transactions
- Properties: type, amount, category, notes, date
- Methods for CSV conversion and string representation

#### BudgetTracker Class
- Manages the collection of transactions
- Handles file I/O operations
- Provides filtering and summary functionality
- Input validation and error handling

### Data Storage
- Uses CSV format for easy readability
- Automatic backup and recovery
- UTF-8 encoding for international character support

## 🎯 Example Usage

### Sample Session
```
🚀 Welcome to Budget Tracker!

==================================================
💰 BUDGET TRACKER
==================================================
1. Add Transaction
2. List All Transactions
3. Filter Transactions
4. View Summary
5. Exit
--------------------------------------------------
Enter your choice (1-5): 1

➕ ADD TRANSACTION
------------------------------
Enter type (income/expense): income
Enter amount: $2500
Enter category: Salary
Enter notes (optional): Monthly salary
✅ Income of $2500.00 added successfully!

==================================================
💰 BUDGET TRACKER
==================================================
1. Add Transaction
2. List All Transactions
3. Filter Transactions
4. View Summary
5. Exit
--------------------------------------------------
Enter your choice (1-5): 4

💰 Financial Summary
========================================
Total Income:    $   2500.00
Total Expenses:  $      0.00
----------------------------------------
Net Balance:     $   2500.00
🎉 You're in the green!
```

## 🔧 Error Handling

The application gracefully handles various error scenarios:
- Invalid transaction types
- Non-numeric amounts
- Empty categories
- File I/O errors
- Invalid menu selections

## 📝 Data Format

Transactions are stored in `transactions.txt` using CSV format:
```csv
Date,Type,Amount,Category,Notes
2024-01-15 10:30:00,income,2500.00,Salary,Monthly salary
2024-01-15 14:20:00,expense,45.50,Groceries,Weekly shopping
```

## 🤝 Contributing

Feel free to contribute to this project by:
1. Forking the repository
2. Creating a feature branch
3. Making your changes
4. Submitting a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues or have questions:
1. Check the error messages for guidance
2. Ensure Python 3.6+ is installed
3. Verify file permissions for writing to `transactions.txt`

---

**Happy Budgeting! 💰** 