"""
Virtual Sensor Simulator

Generates realistic air quality data
when hardware is unavailable.
"""

import random


class SensorSimulator:

    @staticmethod
    def generate_air_quality():

        return random.randint(50, 600)

    @staticmethod
    def generate_temperature():

        return round(random.uniform(18, 42), 2)

    @staticmethod
    def generate_humidity():

        return round(random.uniform(25, 90), 2)

    @staticmethod
    def generate_smoke_level():

        return random.randint(0, 100)

    @staticmethod
    def generate_pm25():

        return round(random.uniform(5, 250), 2)

    @staticmethod
    def generate_pm10():

        return round(random.uniform(10, 350), 2)