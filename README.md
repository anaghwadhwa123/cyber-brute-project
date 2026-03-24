# Simple Brute-Force & Intrusion Detection System (IDS)

A "Purple Team" project demonstrating how a dictionary-based brute-force attack works and how to build a basic log-based detection mechanism.

## 🛡️ Project Overview
This project consists of three main components:
1. **Target Server (`app.py`):** A Flask-based web server that logs all login attempts.
2. **Attacker (`attacker.py`):** A Python script simulating a brute-force attack using a common password wordlist.
3. **Defender (`defender.py`):** A monitoring script that parses server logs in real-time and flags suspicious activity based on failed attempt thresholds.

## 🚀 How to Run the Lab
1. **Setup Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt