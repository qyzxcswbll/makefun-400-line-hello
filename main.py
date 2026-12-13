import os
os.makedirs("/output", exist_ok=True)
line = "Legal says 'Hello, World' greets 8 billion people without consent, so 399 lines are the privacy policy and 1 line is the hello."
open("/output/entry.txt", "w").write(line + "\n")
print(line)
