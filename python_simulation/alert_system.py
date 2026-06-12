"""
Alert System Module
"""

class AlertSystem:

    @staticmethod
    def check_alert(aqi):

        if aqi > 200:

            return (
                True,
                "⚠️ HAZARDOUS AIR QUALITY DETECTED!"
            )

        elif aqi > 100:

            return (
                True,
                "⚠️ POLLUTION LEVEL HIGH!"
            )

        return (
            False,
            "Air Quality Normal"
        )