import os
os.makedirs("/output", exist_ok=True)
line = "Boss, my alarm clock unionized overnight and negotiated a two-hour extension; I'm awake now and reporting for duty, slightly betrayed."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
