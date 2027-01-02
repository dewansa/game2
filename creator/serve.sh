#!/bin/sh
# Run the map creator on this computer: http://localhost:8123 (maps are then saved in this browser only)
cd "$(dirname "$0")/web" && exec python3 -m http.server 8123
