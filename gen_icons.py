import json

with open("/tmp/icon_names.txt", "r") as f:
    icon_names = [line.strip() for line in f if line.strip()]
