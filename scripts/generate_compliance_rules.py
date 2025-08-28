import pandas as pd
import random

# Sample rules
rules_list = [
        "All transactions must pass through fraud detection",
        "Customer data must be encrypted before transfer",
        "Loan origination must log all validations",
        "Access logs must be maintained for 6 months",
        "Data retention must comply with GDPR",
        "Data must be backed up daily",
        "All transformations must be audited",
        "Sensitive data must be anonymized in reports",
        "Only authorized systems can access customer data",
        "All data transfers must be logged",
        "Regular security assessments must be performed",
        "Incident response plan must be in place",
        "Compliance with AML regulations is mandatory",
        "Data integrity checks must be performed regularly",
        "All changes to data must be version controlled",
        "Access to production systems must be restricted",
        "Data masking must be applied to sensitive fields",
        "Regular training on data privacy must be conducted",
        "All user activities must be monitored"
        ]

# Generate synthetic compliance rules based on systems
def generate_rules(systems, n=19):
    system_ids = systems['Source_ID'].tolist()
    rules = []
    for i in range(1, 26):
        rules.append({
            'Rule_ID': f"R{i:03d}",
            'Description': random.choice(rules_list),
            'Affected_System_ID': random.choice(system_ids),
        })
    return pd.DataFrame(rules)

# Generate and save
systems = pd.read_csv('./data/financial_lineage_metadata.csv')
df = generate_rules(systems)
df.to_csv('./data/compliance_rules.csv', index=False)
print(f"Generated compliance_rules.csv.")