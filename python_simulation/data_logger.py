"""
Data Logging Module
"""

import csv
import os


class DataLogger:

    FILE_PATH = "data/air_quality_log.csv"

    @classmethod
    def initialize_file(cls):

        if not os.path.exists(cls.FILE_PATH):

            with open(
                cls.FILE_PATH,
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
                    "PM2.5",
                    "PM10",
                    "Category",
                    "Alert"
                ])

    @classmethod
    def save_record(
            cls,
            record
    ):

        with open(
            cls.FILE_PATH,
            "a",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow(record)