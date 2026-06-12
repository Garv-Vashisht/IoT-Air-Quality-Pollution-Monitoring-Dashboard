import os
import csv
import random
from datetime import datetime

import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# CREATE REQUIRED FOLDERS
# =====================================

FOLDERS = [
    "data",
    "outputs",
    "outputs/charts",
    "outputs/reports",
    "outputs/alerts",
    "images"
]

for folder in FOLDERS:
    os.makedirs(folder, exist_ok=True)

# =====================================
# AQI FUNCTIONS
# =====================================

def calculate_aqi(sensor_value):

    if sensor_value <= 100:
        return 50

    elif sensor_value <= 200:
        return 100

    elif sensor_value <= 300:
        return 150

    elif sensor_value <= 500:
        return 200

    return 300


def classify_aqi(aqi):

    if aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Moderate"

    elif aqi <= 200:
        return "Poor"

    return "Hazardous"


# =====================================
# SENSOR SIMULATION
# =====================================

def generate_sensor_data():

    mq135 = random.randint(50, 700)

    temperature = round(
        random.uniform(18, 42),
        2
    )

    humidity = round(
        random.uniform(20, 90),
        2
    )

    pm25 = round(
        random.uniform(5, 250),
        2
    )

    pm10 = round(
        random.uniform(10, 350),
        2
    )

    return (
        mq135,
        temperature,
        humidity,
        pm25,
        pm10
    )


# =====================================
# FILES
# =====================================

CSV_FILE = "data/air_quality_log.csv"

if not os.path.exists(CSV_FILE):

    with open(
        CSV_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "MQ135",
            "AQI",
            "Temperature",
            "Humidity",
            "PM25",
            "PM10",
            "Category",
            "Alert"
        ])


# =====================================
# GENERATE DATA
# =====================================

print("\nGenerating Sensor Data...\n")

for _ in range(50):

    mq135, temp, hum, pm25, pm10 = generate_sensor_data()

    aqi = calculate_aqi(mq135)

    category = classify_aqi(aqi)

    alert = (
        "YES"
        if aqi > 100
        else "NO"
    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        CSV_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            mq135,
            aqi,
            temp,
            hum,
            pm25,
            pm10,
            category,
            alert
        ])

    if alert == "YES":

        with open(
            "outputs/alerts/alert_log.txt",
            "a"
        ) as alert_file:

            alert_file.write(
                f"{timestamp} | "
                f"{category} | AQI={aqi}\n"
            )

    print(
        timestamp,
        category,
        f"AQI={aqi}"
    )

# =====================================
# REPORT GENERATION
# =====================================

df = pd.read_csv(CSV_FILE)

latest = df.iloc[-1]

report = f"""
====================================
AIR QUALITY REPORT
====================================

Timestamp: {latest['Timestamp']}
MQ135: {latest['MQ135']}
AQI: {latest['AQI']}
Temperature: {latest['Temperature']}
Humidity: {latest['Humidity']}
PM2.5: {latest['PM25']}
PM10: {latest['PM10']}
Category: {latest['Category']}
Alert: {latest['Alert']}
"""

with open(
    "outputs/reports/daily_report.txt",
    "w"
) as file:

    file.write(report)

print("\nReport Generated")


# =====================================
# AQI CHART
# =====================================

plt.figure(figsize=(10,5))

plt.plot(df["AQI"])

plt.title("AQI Trend")

plt.xlabel("Reading")

plt.ylabel("AQI")

plt.grid(True)

plt.savefig(
    "outputs/charts/aqi_trend.png"
)

plt.close()


# =====================================
# TEMPERATURE CHART
# =====================================

plt.figure(figsize=(10,5))

plt.plot(df["Temperature"])

plt.title("Temperature Trend")

plt.xlabel("Reading")

plt.ylabel("Temperature")

plt.grid(True)

plt.savefig(
    "outputs/charts/temperature_trend.png"
)

plt.close()


# =====================================
# HUMIDITY CHART
# =====================================

plt.figure(figsize=(10,5))

plt.plot(df["Humidity"])

plt.title("Humidity Trend")

plt.xlabel("Reading")

plt.ylabel("Humidity")

plt.grid(True)

plt.savefig(
    "outputs/charts/humidity_trend.png"
)

plt.close()

print("\nCharts Generated")

print("\nProject Execution Completed Successfully")