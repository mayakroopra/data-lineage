import pandas as pd
import random
from faker import Faker

# Initialize Faker for generating realistic names
fake = Faker()

# Systems to simulate
systems = [
    "Oracle_GL", "RiskStore", "ReportingApp", "AnalyticsApp", "AIModelStore",
    "DataWarehouse", "CRMSystem", "DataLake", "SIEMSystem", "ThreatIntel"
]

# Create a mapping of system names to their IDs
system_ids = {sys: f"SYS{idx:02d}" for idx, sys in enumerate(systems)}
system_id_mapping = {sys: system_ids[sys] for sys in systems}

# Sample transformations
transformations = [
    "Currency conversion", "Summation", "Data type normalization", "Feature engineering",
    "FX rate mapping", "Enrichment with CRM data", "Client segmentation",
    "Log parsing & filtering", "Threat scoring algorithm", "Alert aggregation",
    "Data deduplication", "Outlier removal", "Anomaly detection", "Pivot transformation"
]

# Function to generate realistic table names
def generate_table_name():
    table_prefixes = ["gl", "rm", "rpt", "an", "dw", "crm", "dl", "siem", "ti", "ai"]
    table_suffixes = ["entries", "ledger", "balance", "trade", "rates", "clients", "logs", "events", "alerts", "features"]
    return f"{random.choice(table_prefixes)}_{random.choice(table_suffixes)}"

# Sample regions
regions = ['EMEA', 'APAC', 'NAM', 'LATAM', 'Global']

# Generate synthetic metadata
def generate_metadata(num_rows):
    data = []
    for i in range(num_rows):
        src_sys, tgt_sys = random.sample(systems, 2)
        src_id = system_id_mapping[src_sys]
        tgt_id = system_id_mapping[tgt_sys]
        src_table = generate_table_name()
        tgt_table = generate_table_name()
        transformation = random.choice(transformations)
        region = random.choice(regions)
        data.append([region, src_id, src_sys, src_table, tgt_id, tgt_sys, tgt_table, transformation])
    return pd.DataFrame(data, columns=["Region", "Source_ID", "Source_System", "Source_Table", "Target_ID", "Target_System", "Target_Table", "Transformation"])

# Generate and save
n = 500
df = generate_metadata(n)
df.to_csv("./data/financial_lineage_metadata.csv", index=False)
print(f"Generated financial_lineage_metadata.csv with {n} rows.")