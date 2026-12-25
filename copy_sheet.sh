#!/bin/bash
echo "copy_sheet.sh called: $(date)"

cd /home/solarmanager/takeoff_challenge/ || exit

# Make user-installed Python packages available
export PYTHONPATH="/home/solarmanager/.local/lib/python3.9/site-packages:$PYTHONPATH"

# Run Python
/usr/bin/python3 ./access_sheet.py

