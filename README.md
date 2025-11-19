# AWS Business Area Parser

A simple Python library for parsing and managing AWS account information organized by business areas. This library provides an easy-to-use abstraction for working with business areas, their AWS accounts, and associated cost responsibility email distributions.

## Features

- Parse JSON configuration files containing business area information
- Object-oriented API for working with business areas and AWS accounts
- Query accounts by ID, name, or environment
- Find which business area owns a specific AWS account
- Export data back to JSON format
- Type-safe with dataclasses

## Project Structure

```
aws-business-area-parser/
├── business_area_parser.py  # Main library code
├── sample_data.json         # Sample JSON data file
├── test_parser.py          # Test script with examples
└── README.md               # This file
```

## Installation

No external dependencies required! This library uses only Python standard library modules.

Simply copy the `business_area_parser.py` file to your project or add this directory to your Python path.

## JSON Schema

The library expects JSON data in the following format:

```json
{
  "business_areas": [
    {
      "name": "Engineering",
      "description": "Software Engineering and Development",
      "aws_accounts": [
        {
          "account_id": "123456789012",
          "account_name": "eng-production",
          "environment": "production"
        }
      ],
      "email_distributions": [
        "engineering-leads@company.com",
        "eng-finance@company.com"
      ]
    }
  ]
}
```

## Usage

### Basic Loading

```python
from business_area_parser import BusinessAreaParser, load_business_areas

# Method 1: Using convenience function
parser = load_business_areas('sample_data.json')

# Method 2: Using parser class
parser = BusinessAreaParser()
parser.load_from_file('sample_data.json')

# Method 3: From JSON string
parser = BusinessAreaParser()
parser.load_from_json_string(json_string)
```

### Accessing Business Areas

```python
# Get a specific business area
engineering = parser.get_business_area("Engineering")
print(engineering.name)
print(engineering.description)
print(engineering.aws_accounts)
print(engineering.email_distributions)

# Get all business areas
all_areas = parser.get_all_business_areas()

# Get business area names
names = parser.get_business_area_names()
```

### Querying Accounts

```python
# Find which business area owns an account
business_area = parser.get_business_area_by_account_id("123456789012")

# Get all account IDs
all_ids = parser.get_all_account_ids()

# Get accounts by environment within a business area
engineering = parser.get_business_area("Engineering")
prod_accounts = engineering.get_accounts_by_environment("production")

# Get account by ID within a business area
account = engineering.get_account_by_id("123456789012")

# Get account by name
account = engineering.get_account_by_name("eng-production")
```

### Statistics

```python
# Total accounts across all business areas
total = parser.get_total_accounts()

# Accounts in a specific business area
engineering = parser.get_business_area("Engineering")
eng_total = engineering.get_total_accounts()

# Get all account IDs for a business area
account_ids = engineering.get_account_ids()
```

### Modifying Data

```python
from business_area_parser import AWSAccount

# Add a new account to a business area
engineering = parser.get_business_area("Engineering")
new_account = AWSAccount(
    account_id="999999999999",
    account_name="eng-sandbox",
    environment="development"
)
engineering.add_account(new_account)

# Add an email distribution
engineering.add_email("new-team@company.com")
```

### Exporting Data

```python
# Export to dictionary
data_dict = parser.to_dict()

# Export to JSON string
json_string = parser.to_json(indent=2)

# Save to file
with open('output.json', 'w') as f:
    f.write(parser.to_json())
```

## Running Tests

Run the included test script to see examples of all functionality:

```bash
cd ~/Projects/aws-business-area-parser
python test_parser.py
```

## API Reference

### Classes

#### `AWSAccount`
Represents an AWS account.

**Attributes:**
- `account_id` (str): AWS account ID
- `account_name` (str): Human-readable account name
- `environment` (str): Environment type (e.g., production, staging, development)

**Methods:**
- `from_dict(data)`: Create instance from dictionary

#### `BusinessArea`
Represents a business area with associated AWS accounts and contacts.

**Attributes:**
- `name` (str): Business area name
- `description` (str): Business area description
- `aws_accounts` (List[AWSAccount]): List of AWS accounts
- `email_distributions` (List[str]): List of email addresses for cost responsibility

**Methods:**
- `from_dict(data)`: Create instance from dictionary
- `get_account_by_id(account_id)`: Find account by ID
- `get_account_by_name(account_name)`: Find account by name
- `get_accounts_by_environment(environment)`: Get accounts for environment
- `get_account_ids()`: Get list of all account IDs
- `add_account(account)`: Add an AWS account
- `add_email(email)`: Add an email distribution
- `get_total_accounts()`: Get total number of accounts

#### `BusinessAreaParser`
Main parser class for managing business areas.

**Methods:**
- `load_from_file(file_path)`: Load from JSON file
- `load_from_dict(data)`: Load from dictionary
- `load_from_json_string(json_string)`: Load from JSON string
- `get_business_area(name)`: Get business area by name
- `get_all_business_areas()`: Get all business areas
- `get_business_area_by_account_id(account_id)`: Find business area owning account
- `get_all_account_ids()`: Get all account IDs
- `get_total_accounts()`: Get total number of accounts
- `get_business_area_names()`: Get list of business area names
- `to_dict()`: Convert to dictionary
- `to_json(indent)`: Convert to JSON string

## Example Use Cases

### Cost Allocation Report
```python
parser = load_business_areas('sample_data.json')

for business_area in parser.get_all_business_areas():
    print(f"Business Area: {business_area.name}")
    print(f"Cost Contacts: {', '.join(business_area.email_distributions)}")
    print(f"Account IDs: {', '.join(business_area.get_account_ids())}")
    print()
```

### Account Lookup
```python
parser = load_business_areas('sample_data.json')
account_id = "123456789012"

business_area = parser.get_business_area_by_account_id(account_id)
if business_area:
    print(f"Account {account_id} belongs to {business_area.name}")
    print(f"Contact these emails for cost inquiries:")
    for email in business_area.email_distributions:
        print(f"  - {email}")
```

## License

This is a simple utility library. Feel free to use and modify as needed.
