"""
AQI Calculator Module
IoT Air Quality & Pollution Monitoring Dashboard

Calculates AQI category from sensor values.
"""

class AQICalculator:

    @staticmethod
    def calculate_aqi(mq135_value):
        """
        Estimate AQI from MQ135 sensor reading.
        """

        if mq135_value <= 100:
            return 40

        elif mq135_value <= 200:
            return 80

        elif mq135_value <= 300:
            return 120

        elif mq135_value <= 500:
            return 180

        return 300

    @staticmethod
    def classify_aqi(aqi):

        if aqi <= 50:
            return "Good 🟢"

        elif aqi <= 100:
            return "Moderate 🟡"

        elif aqi <= 200:
            return "Poor 🔴"

        return "Hazardous ⚫"

    @staticmethod
    def get_alert_status(aqi):

        if aqi <= 100:
            return "SAFE"

        elif aqi <= 200:
            return "WARNING"

        return "DANGER"