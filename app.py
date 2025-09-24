# app.py
import time
import datetime
import signal

running = True

def stop(signum, frame):
    global running
    running = False

signal.signal(signal.SIGINT, stop)
signal.signal(signal.SIGTERM, stop)

def main():
    while running:
        ts = datetime.datetime.utcnow().isoformat() + "Z"
        # append to file in /data
        with open("/data/log.txt", "a") as f:
            f.write(ts + "\n")
        # also print so you can see it with `docker logs`
        print("wrote:", ts, flush=True)
        time.sleep(2)

if __name__ == "__main__":
    main()
