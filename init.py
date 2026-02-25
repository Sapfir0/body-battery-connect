#!/usr/bin/env python3
from garmy import APIClient, AuthClient


def main():
    """Demonstrate raw Body Battery data access."""

    auth_client = AuthClient()
    api_client = APIClient(auth_client=auth_client)
    # Metrics are auto-discovered when first accessed
    # Authenticate (you'll need to implement your preferred auth method)
    auth_client.login('alexander.yurev@internet.ru', '94Hohatu')

    try:
        # Get Body Battery accessor using modern API
        body_battery = api_client.metrics.get("body_battery")
        # Get today's Body Battery data
        battery = body_battery.get()
        # Calculate Body Battery summary from readings
        readings = battery.body_battery_readings

        end_level = readings[-1].level

        # Show body battery readings if available
        if battery.body_battery_readings:
            readings = battery.body_battery_readings

            # Current status
            if readings:
                current = readings[-1]
                print(
                    f"\n   Current Status: {current.level}% (status: {current.status})"
                )
        else:
            print("\n   No detailed readings available")

        # Energy level categories
        current_level = end_level
        if current_level >= 75:
            print(f"   🟢 High energy level ({current_level}%) - ready for activities")
        elif current_level >= 50:
            print(f"   🟡 Moderate energy level ({current_level}%) - pace yourself")
        elif current_level >= 25:
            print(
                f"   🟠 Low energy level ({current_level}%) - consider light activities"
            )
        else:
            print(f"   🔴 Very low energy level ({current_level}%) - rest recommended")

    except Exception as e:
        print(f"❌ Error fetching Body Battery data: {e}")
        print("💡 Make sure you're authenticated and have Body Battery data available")


if __name__ == "__main__":
    # Run all demos
    main()

# https://documenter.getpostman.com/view/4508214/RW8FERUn#01532cde-bd94-4693-ab8f-57281bbfa254