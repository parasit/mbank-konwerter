import yaml
from dataclasses import dataclass

@dataclass
class LedgerEntry:
    date: str
    description: str
    amount: str
    target_account: str = "Expenses:Unknown"
    source_account: str = "Assets:mBank:Checking"
    currency: str = "PLN"

    def __str__(self):
        """To sprawia, że print(entry) wypluwa gotowy format Ledger."""
        # Usuwamy spacje z kwoty (separator tysięcy mBanku)
        clean_amount = self.amount.replace(' ', '')
        
        entry = [
            f"{self.date} * {self.description}",
            f"    {self.target_account:<30}    {clean_amount}{self.currency}",
            f"    {self.source_account}",
            "" # Pusta linia na końcu
        ]
        return "\n".join(entry)


class LedgerMappings:

    def __init__(self):
        with open('rules.yaml', 'r', encoding='utf-8') as f:
            self.mappings = yaml.safe_load(f)['rules']

    def __str__(self):
        return str(self.mappings)
    
    def find_rule(self, tx):
        for rule in self.mappings:
            match = True
            for field, pattern in rule['filters'].items():
                value = str(tx.get(field, "")).upper()
                patterns = pattern if isinstance(pattern, list) else [pattern]
                if not any(str(p).upper() in value for p in patterns):
                    match = False
                    break
            
            if match:
                return rule  # Zwracamy cały słownik reguły
        return None

    def get_entry(self, tx):
        rule = self.find_rule(tx)
        if rule:
            target_account = rule['target']
            description = rule.get('description', tx.get('Opis operacji'))
        else:
            target_account = "Expenses:Unknown"
            description = tx.get('Opis operacji')
        
        return LedgerEntry(
            date=tx.get('Data operacji'),
            description=description,
            amount=tx.get('Kwota'),
            target_account=target_account
        )

