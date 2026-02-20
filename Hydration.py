import time
import logging
from datetime import datetime
from plyer import notification


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class HydrationTracker:

    def __init__(self, interval_minutes, start_hour, end_hour, daily_goal_ml):
        self.interval_seconds = interval_minutes * 60
        self.start_hour = start_hour
        self.end_hour = end_hour
        self.daily_goal = daily_goal_ml
        self.total_intake = 0

    def is_active_time(self):
        current_hour = datetime.now().hour
        return self.start_hour <= current_hour < self.end_hour

    def send_reminder(self):
        notification.notify(
            title="Hydration Reminder 💧",
            message="Take a short break and drink some water.",
            timeout=8
        )
        logging.info("Reminder sent")

    def add_intake(self, amount):
        self.total_intake += amount
        logging.info(f"Water intake recorded: {amount} ml")

    def show_status(self):
        remaining = max(self.daily_goal - self.total_intake, 0)
        print("\n----------------------------------")
        print(f"Total intake: {self.total_intake} ml")
        print(f"Remaining to goal: {remaining} ml")
        print("----------------------------------\n")

    def goal_achieved(self):
        return self.total_intake >= self.daily_goal

    def start(self):
        print("\nSmart Hydration Tracker Started 💧")
        print("Stay consistent. Small habits build discipline.")
        print("Press Ctrl + C anytime to exit.\n")

        try:
            while True:

                if self.is_active_time():
                    self.send_reminder()
                    self.show_status()

                    user_input = input("How much water did you drink? (ml or press Enter to skip): ").strip()

                    if user_input:
                        if user_input.isdigit():
                            self.add_intake(int(user_input))
                        else:
                            print("Please enter a valid number in ml.")

                    if self.goal_achieved():
                        print("\n🎉 You achieved your daily hydration goal!")
                        print("Consistency like this builds winners.\n")
                        break

                time.sleep(self.interval_seconds)

        except KeyboardInterrupt:
            print("\nTracker stopped. Keep taking care of yourself 💧")
            logging.info("Application stopped manually")


def get_valid_input(prompt, min_value, max_value):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            value = int(value)
            if min_value <= value <= max_value:
                return value
        print("Invalid input. Please try again.")


if __name__ == "__main__":

    print("=== Smart Hydration Tracker (Backend Edition) ===\n")

    interval = get_valid_input("Reminder interval (minutes): ", 1, 180)
    start_hour = get_valid_input("Start hour (0-23): ", 0, 23)
    end_hour = get_valid_input("End hour (0-23): ", 0, 23)
    goal = get_valid_input("Daily goal (ml): ", 500, 10000)

    tracker = HydrationTracker(interval, start_hour, end_hour, goal)
    tracker.start()