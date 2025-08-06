#!/usr/bin/env python3
"""
Test script for Budget Tracker application.
This script tests the core functionality of the BudgetTracker and Transaction classes.
"""

import os
import tempfile
import unittest
from budget_tracker import Transaction, BudgetTracker


class TestTransaction(unittest.TestCase):
    """Test cases for the Transaction class."""
    
    def test_transaction_creation(self):
        """Test creating a transaction with all parameters."""
        transaction = Transaction("income", 1000.0, "Salary", "Monthly salary")
        self.assertEqual(transaction.transaction_type, "income")
        self.assertEqual(transaction.amount, 1000.0)
        self.assertEqual(transaction.category, "Salary")
        self.assertEqual(transaction.notes, "Monthly salary")
        self.assertIsNotNone(transaction.date)
    
    def test_transaction_string_representation(self):
        """Test the string representation of a transaction."""
        transaction = Transaction("expense", 50.0, "Groceries", "Weekly shopping")
        string_repr = str(transaction)
        self.assertIn("EXPENSE", string_repr)
        self.assertIn("50.00", string_repr)
        self.assertIn("Groceries", string_repr)
    
    def test_csv_conversion(self):
        """Test converting transaction to and from CSV format."""
        original_transaction = Transaction("income", 500.0, "Freelance", "Project payment")
        csv_row = original_transaction.to_csv_row()
        
        # Test that CSV row has correct format
        self.assertEqual(len(csv_row), 5)
        self.assertEqual(csv_row[1], "income")
        self.assertEqual(csv_row[2], "500.0")
        self.assertEqual(csv_row[3], "Freelance")
        
        # Test creating transaction from CSV row
        new_transaction = Transaction.from_csv_row(csv_row)
        self.assertEqual(new_transaction.transaction_type, original_transaction.transaction_type)
        self.assertEqual(new_transaction.amount, original_transaction.amount)
        self.assertEqual(new_transaction.category, original_transaction.category)


class TestBudgetTracker(unittest.TestCase):
    """Test cases for the BudgetTracker class."""
    
    def setUp(self):
        """Set up test environment with temporary file."""
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt')
        self.temp_filename = self.temp_file.name
        self.temp_file.close()
    
    def tearDown(self):
        """Clean up test environment."""
        if os.path.exists(self.temp_filename):
            os.unlink(self.temp_filename)
    
    def test_budget_tracker_initialization(self):
        """Test BudgetTracker initialization."""
        tracker = BudgetTracker(self.temp_filename)
        self.assertEqual(tracker.filename, self.temp_filename)
        self.assertEqual(len(tracker.transactions), 0)
    
    def test_add_transaction(self):
        """Test adding a valid transaction."""
        tracker = BudgetTracker(self.temp_filename)
        result = tracker.add_transaction("income", 1000.0, "Salary", "Test salary")
        self.assertTrue(result)
        self.assertEqual(len(tracker.transactions), 1)
        self.assertEqual(tracker.transactions[0].amount, 1000.0)
    
    def test_add_invalid_transaction(self):
        """Test adding invalid transactions."""
        tracker = BudgetTracker(self.temp_filename)
        
        # Test invalid transaction type
        result = tracker.add_transaction("invalid", 100.0, "Test", "")
        self.assertFalse(result)
        
        # Test negative amount
        result = tracker.add_transaction("income", -100.0, "Test", "")
        self.assertFalse(result)
        
        # Test empty category
        result = tracker.add_transaction("income", 100.0, "", "")
        self.assertFalse(result)
    
    def test_save_and_load_transactions(self):
        """Test saving and loading transactions."""
        tracker = BudgetTracker(self.temp_filename)
        
        # Add some transactions
        tracker.add_transaction("income", 1000.0, "Salary", "Test salary")
        tracker.add_transaction("expense", 50.0, "Groceries", "Test groceries")
        
        # Create new tracker instance to test loading
        new_tracker = BudgetTracker(self.temp_filename)
        self.assertEqual(len(new_tracker.transactions), 2)
        self.assertEqual(new_tracker.transactions[0].transaction_type, "income")
        self.assertEqual(new_tracker.transactions[1].transaction_type, "expense")
    
    def test_view_summary(self):
        """Test financial summary calculation."""
        tracker = BudgetTracker(self.temp_filename)
        
        # Add income and expenses
        tracker.add_transaction("income", 1000.0, "Salary", "")
        tracker.add_transaction("expense", 300.0, "Groceries", "")
        tracker.add_transaction("income", 500.0, "Freelance", "")
        tracker.add_transaction("expense", 200.0, "Transportation", "")
        
        # Calculate expected values
        total_income = 1000.0 + 500.0
        total_expenses = 300.0 + 200.0
        net_balance = total_income - total_expenses
        
        # Test summary calculation
        income_sum = sum(t.amount for t in tracker.transactions if t.transaction_type == 'income')
        expense_sum = sum(t.amount for t in tracker.transactions if t.transaction_type == 'expense')
        balance = income_sum - expense_sum
        
        self.assertEqual(income_sum, total_income)
        self.assertEqual(expense_sum, total_expenses)
        self.assertEqual(balance, net_balance)
    
    def test_get_categories(self):
        """Test getting unique categories."""
        tracker = BudgetTracker(self.temp_filename)
        
        tracker.add_transaction("income", 1000.0, "Salary", "")
        tracker.add_transaction("expense", 50.0, "Groceries", "")
        tracker.add_transaction("expense", 30.0, "Groceries", "")  # Duplicate category
        
        categories = tracker.get_categories()
        self.assertEqual(len(categories), 2)  # Should have 2 unique categories
        self.assertIn("Salary", categories)
        self.assertIn("Groceries", categories)


def run_demo():
    """Run a quick demo of the application."""
    print(" Running Budget Tracker Demo...")
    print("=" * 50)
    
    # Create a temporary tracker
    tracker = BudgetTracker("demo_transactions.txt")
    
    # Add some sample transactions
    print("Adding sample transactions...")
    tracker.add_transaction("income", 2500.0, "Salary", "Monthly salary")
    tracker.add_transaction("expense", 45.50, "Groceries", "Weekly shopping")
    tracker.add_transaction("expense", 25.0, "Transportation", "Gas")
    tracker.add_transaction("income", 500.0, "Freelance", "Web project")
    
    # Display transactions
    print("\nListing all transactions:")
    tracker.list_transactions()
    
    # Show summary
    print("\nFinancial Summary:")
    tracker.view_summary()
    
    # Test filtering
    print("\nFiltering by type (income):")
    tracker.list_transactions(transaction_type="income")
    
    print("\nFiltering by category (Groceries):")
    tracker.list_transactions(category="Groceries")
    
    # Clean up
    if os.path.exists("demo_transactions.txt"):
        os.unlink("demo_transactions.txt")
    
    print("\n Demo completed successfully!")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        run_demo()
    else:
        # Run unit tests
        print(" Running Budget Tracker Tests...")
        unittest.main(verbosity=2) 