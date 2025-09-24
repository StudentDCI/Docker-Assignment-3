# Docker Volume Persistence Demo

## What this does
- `app.py` writes a timestamp to `/data/log.txt` every 2 seconds.

## How to run (short)
1. Build:
   ```bash
   docker build -t writer-app .
