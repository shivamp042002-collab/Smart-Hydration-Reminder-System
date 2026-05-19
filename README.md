<div align="center">

# Smart Hydration Tracker

A Python-based desktop hydration reminder system designed to encourage healthy water intake habits through automated notifications and intake tracking.

<img src="https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python">
<img src="https://img.shields.io/badge/Desktop-App-green?style=flat-square">
<img src="https://img.shields.io/badge/Health-Tech-orange?style=flat-square">

</div>

---

## Overview

Smart Hydration Tracker is a lightweight Python application developed to help users maintain proper daily hydration habits.

The system sends periodic desktop notifications reminding users to drink water, tracks daily water intake, and monitors hydration goals in real time.

The project demonstrates practical implementation of:

- Python object-oriented programming
- Desktop notifications
- Logging systems
- Time-based automation
- Health-focused productivity tools

---

## Features

✔ Automated hydration reminders  
✔ Desktop notifications using Plyer  
✔ Daily water intake tracking  
✔ Configurable reminder intervals  
✔ Custom hydration goals  
✔ Active hour scheduling  
✔ Real-time hydration status  
✔ Logging and monitoring system  
✔ Command-line interaction  

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Plyer | Desktop Notifications |
| Logging Module | Activity Tracking |
| Datetime | Time Management |
| OOP Concepts | Application Structure |

---

## Project Structure

```text
Smart-Hydration-Tracker/
│
├── hydration_tracker.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/yourusername/Smart-Hydration-Tracker.git
cd Smart-Hydration-Tracker
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install plyer
```

---

## Usage

Run the application:

```bash
python hydration_tracker.py
```

The program will ask for:

- Reminder interval
- Active start hour
- Active end hour
- Daily hydration goal

After setup, the tracker will begin monitoring hydration activity and sending reminders automatically.

---

## Example Workflow

```text
=== Smart Hydration Tracker ===

Reminder interval (minutes): 30
Start hour: 8
End hour: 22
Daily goal (ml): 3000
```

The application then:
- sends hydration reminders
- tracks intake
- calculates remaining goal
- displays hydration status

---

## Key Functionalities

### Hydration Reminder

The system sends desktop notifications at user-defined intervals.

### Intake Tracking

Users can manually record water consumption in milliliters.

### Goal Monitoring

The application calculates remaining intake required to achieve the daily hydration target.

### Active Time Scheduling

Notifications only run during selected active hours.

### Logging

All reminder activities and intake updates are logged for monitoring purposes.

---

## Educational Objectives

This project demonstrates:

- Python class design
- Modular programming
- Notification systems
- Time scheduling
- User interaction handling
- Health-tech software concepts

---

## Future Improvements

- GUI interface using Tkinter or PyQt
- Data visualization dashboard
- Database integration
- Cloud synchronization
- Mobile application version
- AI-based hydration prediction
- Smartwatch integration

---

## Applications

- Personal productivity
- Health monitoring
- Fitness routines
- Workplace wellness
- Habit-building systems

---

## Disclaimer

This project was developed for educational and personal productivity purposes only.

---

## Author

Shivam  
Python & Software Development Enthusiast

---

## License

This project is available for academic and educational use.
