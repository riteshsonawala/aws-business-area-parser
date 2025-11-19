"""
AWS Business Area Parser Library

This library provides classes and utilities to parse and manage
AWS account information organized by business areas.
"""

import json
from typing import List, Dict, Optional
from dataclasses import dataclass, field


@dataclass
class AWSAccount:
    """Represents an AWS account with its metadata."""

    account_id: str
    account_name: str
    environment: str

    def __repr__(self) -> str:
        return f"AWSAccount(id={self.account_id}, name={self.account_name}, env={self.environment})"

    @classmethod
    def from_dict(cls, data: Dict) -> 'AWSAccount':
        """Create an AWSAccount instance from a dictionary."""
        return cls(
            account_id=data['account_id'],
            account_name=data['account_name'],
            environment=data['environment']
        )


@dataclass
class BusinessArea:
    """Represents a business area with its AWS accounts and contact information."""

    name: str
    description: str
    aws_accounts: List[AWSAccount] = field(default_factory=list)
    email_distributions: List[str] = field(default_factory=list)

    def __repr__(self) -> str:
        return f"BusinessArea(name={self.name}, accounts={len(self.aws_accounts)}, emails={len(self.email_distributions)})"

    @classmethod
    def from_dict(cls, data: Dict) -> 'BusinessArea':
        """Create a BusinessArea instance from a dictionary."""
        return cls(
            name=data['name'],
            description=data['description'],
            aws_accounts=[AWSAccount.from_dict(acc) for acc in data.get('aws_accounts', [])],
            email_distributions=data.get('email_distributions', [])
        )

    def get_account_by_id(self, account_id: str) -> Optional[AWSAccount]:
        """Find an AWS account by its ID."""
        for account in self.aws_accounts:
            if account.account_id == account_id:
                return account
        return None

    def get_account_by_name(self, account_name: str) -> Optional[AWSAccount]:
        """Find an AWS account by its name."""
        for account in self.aws_accounts:
            if account.account_name == account_name:
                return account
        return None

    def get_accounts_by_environment(self, environment: str) -> List[AWSAccount]:
        """Get all accounts for a specific environment."""
        return [acc for acc in self.aws_accounts if acc.environment == environment]

    def get_account_ids(self) -> List[str]:
        """Get a list of all account IDs in this business area."""
        return [acc.account_id for acc in self.aws_accounts]

    def add_account(self, account: AWSAccount) -> None:
        """Add an AWS account to this business area."""
        self.aws_accounts.append(account)

    def add_email(self, email: str) -> None:
        """Add an email distribution to this business area."""
        if email not in self.email_distributions:
            self.email_distributions.append(email)

    def get_total_accounts(self) -> int:
        """Get the total number of accounts in this business area."""
        return len(self.aws_accounts)


class BusinessAreaParser:
    """Parser for business area configuration files."""

    def __init__(self):
        self.business_areas: Dict[str, BusinessArea] = {}

    def load_from_file(self, file_path: str) -> None:
        """Load business areas from a JSON file."""
        with open(file_path, 'r') as f:
            data = json.load(f)
        self.load_from_dict(data)

    def load_from_dict(self, data: Dict) -> None:
        """Load business areas from a dictionary."""
        self.business_areas.clear()
        for ba_data in data.get('business_areas', []):
            business_area = BusinessArea.from_dict(ba_data)
            self.business_areas[business_area.name] = business_area

    def load_from_json_string(self, json_string: str) -> None:
        """Load business areas from a JSON string."""
        data = json.loads(json_string)
        self.load_from_dict(data)

    def get_business_area(self, name: str) -> Optional[BusinessArea]:
        """Get a business area by name."""
        return self.business_areas.get(name)

    def get_all_business_areas(self) -> List[BusinessArea]:
        """Get all business areas."""
        return list(self.business_areas.values())

    def get_business_area_by_account_id(self, account_id: str) -> Optional[BusinessArea]:
        """Find which business area owns a specific account ID."""
        for business_area in self.business_areas.values():
            if business_area.get_account_by_id(account_id):
                return business_area
        return None

    def get_all_account_ids(self) -> List[str]:
        """Get all account IDs across all business areas."""
        account_ids = []
        for business_area in self.business_areas.values():
            account_ids.extend(business_area.get_account_ids())
        return account_ids

    def get_total_accounts(self) -> int:
        """Get the total number of accounts across all business areas."""
        return sum(ba.get_total_accounts() for ba in self.business_areas.values())

    def get_business_area_names(self) -> List[str]:
        """Get a list of all business area names."""
        return list(self.business_areas.keys())

    def to_dict(self) -> Dict:
        """Convert the parser data back to a dictionary format."""
        return {
            'business_areas': [
                {
                    'name': ba.name,
                    'description': ba.description,
                    'aws_accounts': [
                        {
                            'account_id': acc.account_id,
                            'account_name': acc.account_name,
                            'environment': acc.environment
                        }
                        for acc in ba.aws_accounts
                    ],
                    'email_distributions': ba.email_distributions
                }
                for ba in self.business_areas.values()
            ]
        }

    def to_json(self, indent: int = 2) -> str:
        """Convert the parser data to a JSON string."""
        return json.dumps(self.to_dict(), indent=indent)

    def __repr__(self) -> str:
        return f"BusinessAreaParser(business_areas={len(self.business_areas)}, total_accounts={self.get_total_accounts()})"


def load_business_areas(file_path: str) -> BusinessAreaParser:
    """Convenience function to load business areas from a file."""
    parser = BusinessAreaParser()
    parser.load_from_file(file_path)
    return parser
