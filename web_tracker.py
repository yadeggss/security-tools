import requests
import time
from datetime import datetime

# This dictionary keeps track of each URL's last known status
# So we can detect when a site goes from UP to DOWN or vice versa
previous_status = {}

def check_website(url):
    """Check if a website is up or down and measure response time."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    try:
        # Send a GET request to the URL, timeout after 5 seconds
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()
        
        # Calculate response time in milliseconds
        response_time = round((end_time - start_time) * 1000, 2)
        
        # If status code is 200-399, site is up
        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"
            
    except requests.exceptions.ConnectionError:
        # This triggers if there's no internet or the site is unreachable
        status = "DOWN"
        response_time = None
    except requests.exceptions.Timeout:
        # This triggers if the site takes longer than 5 seconds to respond
        status = "DOWN - TIMEOUT"
        response_time = None
    except requests.exceptions.InvalidURL:
        # This triggers if the URL format is invalid
        status = "INVALID URL"
        response_time = None

    return timestamp, status, response_time


def log_result(url, timestamp, status, response_time):
    """Save the result to a log file and print to terminal."""
    
    # Format the response time nicely
    if response_time is not None:
        time_str = f"{response_time}ms"
    else:
        time_str = "N/A"
    
    # Build the log line
    log_line = f"[{timestamp}] {url} | Status: {status} | Response Time: {time_str}"
    
    # Check if status changed since last check — trigger alert if so
    if url in previous_status and previous_status[url] != status:
        alert = f"\n🚨 ALERT: {url} changed from {previous_status[url]} to {status} at {timestamp}\n"
        print(alert)
        
        # Save alert to log file too
        with open("tracker_log.txt", "a") as f:
            f.write(alert + "\n")
    
    # Update the previous status
    previous_status[url] = status
    
    # Print live update to terminal
    if status == "UP":
        print(f"✅ {log_line}")
    else:
        print(f"❌ {log_line}")
    
    # Save to log file (append mode so we don't overwrite old results)
    with open("tracker_log.txt", "a") as f:
        f.write(log_line + "\n")


def get_urls_from_user():
    """Ask the user to enter the URLs they want to track."""
    print("\n🌐 Web Tracker - Enter the URLs you want to monitor")
    print("Type each URL and press Enter. Type 'done' when finished.\n")
    
    urls = []
    while True:
        url = input("Enter URL (or 'done' to start tracking): ").strip()
        
        if url.lower() == 'done':
            if len(urls) == 0:
                print("⚠️  Please enter at least one URL.")
                continue
            break
        
        # Add https:// if user forgot it
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url
            print(f"  → Added https:// automatically: {url}")
        
        urls.append(url)
        print(f"  ✅ Added {url}")
    
    return urls


def start_tracker(urls, interval=15):
    """Main loop — checks all URLs every 15 seconds until user quits."""
    print(f"\n🚀 Tracking {len(urls)} URL(s) every {interval} seconds...")
    print("Press Ctrl+C to quit\n")
    print("-" * 60)
    
    try:
        while True:
            # Check every URL in the list
            for url in urls:
                timestamp, status, response_time = check_website(url)
                log_result(url, timestamp, status, response_time)
            
            print("-" * 60)
            
            # Wait 15 seconds before next round of checks
            time.sleep(interval)
            
    except KeyboardInterrupt:
        # This triggers when user presses Ctrl+C
        print("\n\n👋 Tracker stopped. Results saved to tracker_log.txt")


# --- Entry point ---
urls = get_urls_from_user()
start_tracker(urls)