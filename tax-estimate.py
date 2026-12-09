# Estimate your quarterly tax set-aside from your mileage log.
# Update MILEAGE_RATE to the current IRS standard mileage rate.
import csv

MILEAGE_RATE = 0.70  # dollars per business mile (check IRS.gov for the current year)
SET_ASIDE = 0.25     # set aside 25% of net gig income for taxes (adjust to your bracket)

total_miles = 0.0
with open("mileage-log.csv", newline="") as f:
    for row in csv.DictReader(f):
        total_miles += float(row["miles"])

deduction = total_miles * MILEAGE_RATE
print(f"Business miles: {total_miles:.1f}")
print(f"Estimated mileage deduction: ${deduction:,.2f}")
print(f"Suggested tax set-aside rate: {SET_ASIDE:.0%} of net income")
