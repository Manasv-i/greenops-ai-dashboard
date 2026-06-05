import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

carbon_factors = {
    "us-east-1": 0.45,
    "eu-north-1": 0.12,
    "ap-south-1": 0.62,
    "ap-southeast-1": 0.39
}

providers = ["AWS", "Azure"]

projects = [
    "Project Alpha",
    "Project Beta",
    "Project Gamma",
    "Project Delta"
]

services = [
    "EC2",
    "S3",
    "RDS",
    "Lambda",
    "Azure VM",
    "Blob Storage"
]

regions = list(carbon_factors.keys())

rows = []

start_date = datetime.now() - timedelta(days=730)

for day in range(730):

    current_date = start_date + timedelta(days=day)

    for project in projects:

        provider = np.random.choice(providers)
        region = np.random.choice(regions)
        service = np.random.choice(services)

        vm_count = np.random.randint(10, 100)

        cpu_utilization = np.random.randint(10, 95)

        storage_gb = np.random.randint(100, 5000)

        seasonal_factor = 1 + 0.2 * np.sin(day / 50)

        cost = (
            vm_count
            * np.random.uniform(1.5, 3.5)
            * seasonal_factor
        )

        energy_kwh = (
            vm_count
            * np.random.uniform(2, 6)
            * seasonal_factor
        )

        co2e = (
            energy_kwh
            * carbon_factors[region]
        )

        rows.append([
            current_date.date(),
            provider,
            region,
            project,
            service,
            round(cost, 2),
            vm_count,
            cpu_utilization,
            storage_gb,
            round(energy_kwh, 2),
            round(co2e, 2)
        ])

df = pd.DataFrame(
    rows,
    columns=[
        "date",
        "provider",
        "region",
        "project",
        "service",
        "cost",
        "vm_count",
        "cpu_utilization",
        "storage_gb",
        "energy_kwh",
        "co2e"
    ]
)

df.to_csv(
    "data/cloud_usage.csv",
    index=False
)

print(df.head())

print("\nDataset saved to data/cloud_usage.csv")