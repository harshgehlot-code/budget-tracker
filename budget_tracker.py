import os
import csv
from datetime import datetime
from typing import List, Optional


class Transaction:
    """Represents a single financial transaction (income or expense)."""
    
    def __init__(self, transaction_type: str, amount: float, category: str, notes: str = "", date: str = None):
        """
        Initialize a transaction.
        
        Args:
            transaction_type: 'income' or 'expense'
            amount: Transaction amount (positive number)
            category: Transaction category
            notes: Optional notes
            date: Transaction date (defaults to current date)
        """
        self.transaction_type = transaction_type.lower()
        self.amount = float(amount)
        self.category = category
        self.notes = notes
        self.date = date if date else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self) -> str:
        """String representation of the transaction."""
        return f"{self.date} | {self.transaction_type.upper()} | ${self.amount:.2f} | {self.category} | {self.notes}"
    
    def to_csv_row(self) -> List[str]:
        """Convert transaction to CSV row format."""
        return [self.date, self.transaction_type, str(self.amount), self.category, self.notes]
    
    @classmethod
    def from_csv_row(cls, row: List[str]) -> 'Transaction':
        """Create transaction from CSV row."""
        return cls(row[1], float(row[2]), row[3], row[4], row[0])


class BudgetTracker:
    """Manages transactions and provides user operations."""
    
    def __init__(self, filename: str = "transactions.txt"):
        """
        Initialize the budget tracker.
        
        Args:
            filename: Name of the file to store transactions
        """
        self.filename = filename
        self.transactions: List[Transaction] = []
        self.load_transactions()
    
    def add_transaction(self, transaction_type: str, amount: float, category: str, notes: str = "") -> bool:
        """
        Add a new transaction.
        
        Args:
            transaction_type: 'income' or 'expense'
            amount: Transaction amount
            category: Transaction category
            notes: Optional notes
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if transaction_type.lower() not in ['income', 'expense']:
                print(" Error: Transaction type must be 'income' or 'expense'")
                return False
            
            if amount <= 0:
                print(" Error: Amount must be greater than 0")
                return False
            
            if not category.strip():
                print(" Error: Category cannot be empty")
                return False
            
            transaction = Transaction(transaction_type, amount, category, notes)
            self.transactions.append(transaction)
            self.save_transactions()
            print(f" {transaction_type.title()} of ${amount:.2f} added successfully!")
            return True
            
        except ValueError:
            print(" Error: Invalid amount format")
            return False
    
    def list_transactions(self, transaction_type: Optional[str] = None, category: Optional[str] = None) -> None:
        """
        Display all transactions with optional filtering.
        
        Args:
            transaction_type: Filter by 'income' or 'expense'
            category: Filter by category
        """
        if not self.transactions:
            print(" No transactions found.")
            return
        
        filtered_transactions = self.transactions
        
        if transaction_type:
            filtered_transactions = [t for t in filtered_transactions if t.transaction_type == transaction_type.lower()]
        
        if category:
            filtered_transactions = [t for t in filtered_transactions if t.category.lower() == category.lower()]
        
        if not filtered_transactions:
            print(" No transactions match the specified filters.")
            return
        
        print(f"\n Transactions ({len(filtered_transactions)} found):")
        print("=" * 80)
        print(f"{'Date':<20} {'Type':<8} {'Amount':<10} {'Category':<15} {'Notes'}")
        print("-" * 80)
        
        for transaction in filtered_transactions:
            print(f"{transaction.date:<20} {transaction.transaction_type.upper():<8} "
                  f"${transaction.amount:<9.2f} {transaction.category:<15} {transaction.notes}")
    
    def view_summary(self) -> None:
        """Display financial summary."""
        if not self.transactions:
            print(" No transactions to summarize.")
            return
        
        total_income = sum(t.amount for t in self.transactions if t.transaction_type == 'income')
        total_expenses = sum(t.amount for t in self.transactions if t.transaction_type == 'expense')
        net_balance = total_income - total_expenses
        
        print("\n Financial Summary")
        print("=" * 40)
        print(f"Total Income:    ${total_income:>10.2f}")
        print(f"Total Expenses:  ${total_expenses:>10.2f}")
        print("-" * 40)
        print(f"Net Balance:     ${net_balance:>10.2f}")
        
        if net_balance > 0:
            print(" You're in the green!")
        elif net_balance < 0:
            print("  You're in the red - consider reducing expenses.")
        else:
            print("  You're breaking even.")
    
    def get_categories(self) -> List[str]:
        """Get list of all unique categories."""
        return list(set(t.category for t in self.transactions))
    
    def save_transactions(self) -> None:
        """Save transactions to file."""
        try:
            with open(self.filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Date', 'Type', 'Amount', 'Category', 'Notes'])
                for transaction in self.transactions:
                    writer.writerow(transaction.to_csv_row())
        except Exception as e:
            print(f" Error saving transactions: {e}")
    
    def load_transactions(self) -> None:
        """Load transactions from file."""
        if not os.path.exists(self.filename):
            return
        
        try:
            with open(self.filename, 'r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if len(row) >= 5:
                        self.transactions.append(Transaction.from_csv_row(row))
        except Exception as e:
            print(f" Error loading transactions: {e}")


def display_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 50)
    print(" BUDGET TRACKER")
    print("=" * 50)
    print("1. Add Transaction")
    print("2. List All Transactions")
    print("3. Filter Transactions")
    print("4. View Summary")
    print("5. Exit")
    print("-" * 50)


def get_valid_amount() -> Optional[float]:
    """Get and validate amount input."""
    while True:
        try:
            amount = float(input("Enter amount: INR"))
            if amount <= 0:
                print(" Amount must be greater than 0")
                continue
            return amount
        except ValueError:
            print(" Please enter a valid number")


def get_transaction_type() -> Optional[str]:
    """Get and validate transaction type."""
    while True:
        transaction_type = input("Enter type (income/expense): ").lower().strip()
        if transaction_type in ['income', 'expense']:
            return transaction_type
        print(" Please enter 'income' or 'expense'")


def add_transaction_flow(tracker: BudgetTracker) -> None:
    """Handle the add transaction flow."""
    print("\n ADD TRANSACTION")
    print("-" * 30)
    
    # Get transaction type
    transaction_type = get_transaction_type()
    if not transaction_type:
        return
    
    # Get amount
    amount = get_valid_amount()
    if not amount:
        return
    
    # Get category
    category = input("Enter category: ").strip()
    if not category:
        print(" Category cannot be empty")
        return
    
    # Get notes (optional)
    notes = input("Enter notes (optional): ").strip()
    
    # Add transaction
    tracker.add_transaction(transaction_type, amount, category, notes)


def filter_transactions_flow(tracker: BudgetTracker) -> None:
    """Handle the filter transactions flow."""
    print("\n FILTER TRANSACTIONS")
    print("-" * 30)
    print("1. Filter by type")
    print("2. Filter by category")
    print("3. Back to main menu")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        transaction_type = get_transaction_type()
        if transaction_type:
            tracker.list_transactions(transaction_type=transaction_type)
    
    elif choice == "2":
        categories = tracker.get_categories()
        if not categories:
            print(" No categories found.")
            return
        
        print("\nAvailable categories:")
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category}")
        
        try:
            choice = int(input("Enter category number: "))
            if 1 <= choice <= len(categories):
                tracker.list_transactions(category=categories[choice - 1])
            else:
                print(" Invalid category number")
        except ValueError:
            print(" Please enter a valid number")


def main() -> None:
    """Main application loop."""
    print(" Welcome to Budget Tracker!")
    tracker = BudgetTracker()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            add_transaction_flow(tracker)
        
        elif choice == "2":
            tracker.list_transactions()
        
        elif choice == "3":
            filter_transactions_flow(tracker)
        
        elif choice == "4":
            tracker.view_summary()
        
        elif choice == "5":
            print("\n Thank you for using Budget Tracker!")
            print(" Your transactions have been saved.")
            break
        
        else:
            print(" Invalid choice. Please enter a number between 1-5.")


if __name__ == "__main__":
    main() 