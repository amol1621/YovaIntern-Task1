import statistics

ages = [22, 25, 25, 28, 30, 35, 42]

mean_age = statistics.mean(ages)
median_age = statistics.median(ages)
mode_age = statistics.mode(ages)
std_dev_age = statistics.stdev(ages)
age_range = max(ages) - min(ages)

print("Dataset (Ages):", ages)
print("Mean:", round(mean_age, 2))
print("Median:", median_age)
print("Mode:", mode_age)
print("Range:", age_range)
print("Standard Deviation:", round(std_dev_age, 2))