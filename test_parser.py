"""
Test script for the AWS Business Area Parser Library

This script demonstrates how to use the library with the sample data.
"""

import os
from business_area_parser import BusinessAreaParser, load_business_areas


def print_separator(title: str = ""):
    """Print a visual separator."""
    if title:
        print(f"\n{'=' * 60}")
        print(f"  {title}")
        print('=' * 60)
    else:
        print('-' * 60)


def test_basic_loading():
    """Test basic loading of business areas."""
    print_separator("Test 1: Basic Loading")

    # Get the path to the sample data file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')

    # Load using the convenience function
    parser = load_business_areas(sample_file)

    print(f"Parser: {parser}")
    print(f"Number of business areas: {len(parser.get_all_business_areas())}")
    print(f"Total accounts across all areas: {parser.get_total_accounts()}")
    print(f"Business area names: {parser.get_business_area_names()}")


def test_business_area_access():
    """Test accessing specific business areas."""
    print_separator("Test 2: Accessing Business Areas")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')
    parser = load_business_areas(sample_file)

    # Get a specific business area
    engineering = parser.get_business_area("Engineering")
    if engineering:
        print(f"\nBusiness Area: {engineering.name}")
        print(f"Description: {engineering.description}")
        print(f"Number of accounts: {engineering.get_total_accounts()}")
        print(f"Email distributions: {engineering.email_distributions}")
        print(f"\nAWS Accounts:")
        for account in engineering.aws_accounts:
            print(f"  - {account}")


def test_account_queries():
    """Test querying accounts."""
    print_separator("Test 3: Account Queries")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')
    parser = load_business_areas(sample_file)

    # Find business area by account ID
    account_id = "123456789012"
    business_area = parser.get_business_area_by_account_id(account_id)
    if business_area:
        print(f"\nAccount {account_id} belongs to: {business_area.name}")

    # Get all production accounts from Engineering
    engineering = parser.get_business_area("Engineering")
    if engineering:
        prod_accounts = engineering.get_accounts_by_environment("production")
        print(f"\nProduction accounts in Engineering:")
        for account in prod_accounts:
            print(f"  - {account}")

    # Get account by name
    account = engineering.get_account_by_name("eng-staging")
    if account:
        print(f"\nFound account by name: {account}")

    # Get all account IDs
    all_ids = parser.get_all_account_ids()
    print(f"\nAll account IDs across business areas:")
    for acc_id in all_ids:
        print(f"  - {acc_id}")


def test_iteration():
    """Test iterating over business areas."""
    print_separator("Test 4: Iterating Over Business Areas")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')
    parser = load_business_areas(sample_file)

    print("\nSummary by Business Area:")
    for business_area in parser.get_all_business_areas():
        print(f"\n{business_area.name}:")
        print(f"  Accounts: {business_area.get_total_accounts()}")
        print(f"  Account IDs: {', '.join(business_area.get_account_ids())}")
        print(f"  Email contacts: {len(business_area.email_distributions)}")


def test_json_export():
    """Test exporting data back to JSON."""
    print_separator("Test 5: JSON Export")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')
    parser = load_business_areas(sample_file)

    # Export to JSON string
    json_output = parser.to_json(indent=2)
    print("\nExported JSON (first 500 characters):")
    print(json_output[:500] + "...")


def test_manipulation():
    """Test adding accounts and emails."""
    print_separator("Test 6: Data Manipulation")

    # Create a parser and load data
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(current_dir, 'sample_data.json')
    parser = load_business_areas(sample_file)

    # Get Engineering business area
    engineering = parser.get_business_area("Engineering")
    if engineering:
        print(f"\nBefore: {engineering.get_total_accounts()} accounts")

        # Add a new account
        from business_area_parser import AWSAccount
        new_account = AWSAccount(
            account_id="123456789015",
            account_name="eng-testing",
            environment="testing"
        )
        engineering.add_account(new_account)

        print(f"After: {engineering.get_total_accounts()} accounts")

        # Add a new email
        engineering.add_email("new-team@company.com")
        print(f"Email distributions: {engineering.email_distributions}")


def run_all_tests():
    """Run all test functions."""
    print("\n" + "=" * 60)
    print("  AWS Business Area Parser - Test Suite")
    print("=" * 60)

    try:
        test_basic_loading()
        test_business_area_access()
        test_account_queries()
        test_iteration()
        test_json_export()
        test_manipulation()

        print_separator()
        print("\n✓ All tests completed successfully!\n")

    except Exception as e:
        print(f"\n✗ Test failed with error: {e}\n")
        raise


if __name__ == "__main__":
    run_all_tests()