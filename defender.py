import time
import os

LOG_FILE = "access.log"
FAILURE_THRESHOLD = 3 # Flag after 3 failed attempts

def monitor_traffic():
    print("[+] Defender Active. Monitoring logs for suspicious activity...")
    
    # Track which IPs are failing (for this demo, it's just 127.0.0.1)
    failure_count = 0

    while True:
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r") as f:
                content = f.read()
                # Count how many times 'FAILURE' appears in the log
                failure_count = content.count("FAILURE")

                if failure_count >= FAILURE_THRESHOLD:
                    print(f"\n[!!!] ALERT: BRUTE FORCE DETECTED [!!!]")
                    print(f"[SYSTEM] {failure_count} failed attempts found in {LOG_FILE}")
                    print("[ACTION] Mock-blocking IP: 127.0.0.1")
                    
                    # In a real project, you might clear the log or move it
                    # Here, we'll just stop the script to show it worked.
                    break
        
        time.sleep(2) # Check every 2 seconds

if __name__ == "__main__":
    monitor_traffic()