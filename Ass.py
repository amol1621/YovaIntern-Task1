# Store monthly sales figures (in thousands)
monthly_sales = [45, 52, 60, 48, 70, 65]

# Reusable function to compute average
def calculate_average(values):
    return sum(values) / len(values)

# Count months with sales greater than or equal to 55
high_sales_months = 0
for sale in monthly_sales:
    if sale >= 55:
        high_sales_months += 1

print("Monthly Sales:", monthly_sales)
print("Average Sales:", round(calculate_average(monthly_sales), 2))
print("Months >= 55:", high_sales_months)
