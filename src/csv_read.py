import csv

file_path = "/home/ema-i/Desktop/Amdari/weather_last6months_and_current.csv"

with open(file_path, "r") as f:
reader = csv.reader(f)
    for row in reader:
        print(row)