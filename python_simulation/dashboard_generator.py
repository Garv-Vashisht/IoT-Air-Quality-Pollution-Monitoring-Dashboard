"""
Dashboard Graph Generator
"""

import pandas as pd
import matplotlib.pyplot as plt
import os


class DashboardGenerator:

    @staticmethod
    def generate_graphs():

        csv_file = "data/air_quality_log.csv"

        if not os.path.exists(csv_file):

            print("CSV file not found")
            return

        df = pd.read_csv(csv_file)

        os.makedirs(
            "outputs/charts",
            exist_ok=True
        )

        plt.figure(figsize=(10, 5))
        plt.plot(df["AQI"])
        plt.title("AQI Trend")
        plt.xlabel("Reading")
        plt.ylabel("AQI")
        plt.grid()

        plt.savefig(
            "outputs/charts/aqi_trend.png"
        )

        plt.close()

        plt.figure(figsize=(10, 5))
        plt.plot(df["Temperature"])

        plt.title("Temperature Trend")
        plt.xlabel("Reading")
        plt.ylabel("Temperature")

        plt.grid()

        plt.savefig(
            "outputs/charts/temperature_trend.png"
        )

        plt.close()

        plt.figure(figsize=(10, 5))
        plt.plot(df["Humidity"])

        plt.title("Humidity Trend")
        plt.xlabel("Reading")
        plt.ylabel("Humidity")

        plt.grid()

        plt.savefig(
            "outputs/charts/humidity_trend.png"
        )

        plt.close()

        print(
            "Dashboard charts generated successfully."
        )