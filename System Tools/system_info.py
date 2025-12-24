import platform
import os

print("System:", platform.system())
print("Node Name:", platform.node())
print("Release:", platform.release())
print("Processor:", platform.processor())
print("CPU Cores:", os.cpu_count())
