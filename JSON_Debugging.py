import json

appointments_json = """
[
  {
    "name": "Ali Hassan",
    "phone": "03015567890",
    "date": "March 12",
    "time": "3 PM"
  },
  {
    "name": "Sara Khan",
    "phone": "03125567890",
    "date": "March 13",
    "time": "11 AM"
  },
  {
    "name": "Ahmed Raza",
    "phone": "03235567890",
    "date": "March 14",
    "time": "5 PM"
  }
]
"""

def generate_reminder(appointment_data):
    reminders = []

    for appt in appointment_data:
        message = (
            "<friendly tone> Hello " + appt["name"] + ". "
            "<pause:400ms> This is your appointment reminder. "
            "<pause:400ms> Your appointment is scheduled on "
            + appt["date"] + " at " + appt["time"] + ". "
            "<pause:400ms> Please contact the clinic if you need to reschedule."
        )
        reminders.append(message)

    return reminders


def main():
    appointment_data = json.loads(appointments_json)
    reminders = generate_reminder(appointment_data)

    for msg in reminders:
        print(msg)
        print()


if __name__ == "__main__":
    main()

# Debug scenario:
# If JSON parsing fails due to trailing comma in the JSON list,
# fix by removing the comma after the final object.