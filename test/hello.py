import sys
import time

print("DevPro test app")
print("Python", sys.version.split()[0])
for i in range(3):
    print("tick", i + 1)
    time.sleep(0.2)
print("done")
input("Press Enter to close...")
