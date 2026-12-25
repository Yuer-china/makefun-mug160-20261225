line = "Hey, it's your mug on your desk. 3 PM, I'm empty, cold, and wearing yesterday's coffee ring. Refill me, or I tell your keyboard you're napping."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
