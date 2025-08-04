import sys
import os

# 1. File filtering with context manager

# Create 'students.txt' with sample names
with open('students.txt', 'w') as f:
    f.write('\n'.join([
        'Alice',
        'Eve',
        'Oscar',
        'Uma',
        'Bob',
        'Charlie',
        'Ian',
        'David'
    ]))

# Filter names starting with a vowel and write to 'filtered.txt'
vowels = ('A', 'E', 'I', 'O', 'U')
with open('students.txt', 'r') as infile, open('filtered.txt', 'w') as outfile:
    for line in infile:
        name = line.strip()
        if name and name[0].upper() in vowels:
            outfile.write(name + '\n')

# 2. Reverse file content

# Create 'log.txt' with at least 5 lines
with open('log.txt', 'w') as f:
    f.write('\n'.join([
        'First log entry',
        'Second log entry',
        'Third log entry',
        'Fourth log entry',
        'Fifth log entry'
    ]))

# Read all lines and write them in reverse order to 'reversed_log.txt'
with open('log.txt', 'r') as infile:
    lines = infile.readlines()

with open('reversed_log.txt', 'w') as outfile:
    for line in reversed(lines):
        outfile.write(line)

# 3. Modularize student report generator

# report.py
report_code = '''
def generate_report(data: dict) -> str:
    filtered = {k: v for k, v in data.items() if v >= 80}
    if not filtered:
        return "No students scored 80 or above."
    report_lines = ["Student Report (80+):"]
    for name, score in sorted(filtered.items()):
        report_lines.append(f"{name}: {score}")
    return "\\n".join(report_lines)
'''

with open('report.py', 'w') as f:
    f.write(report_code.strip())

# main file to use report.py
import importlib.util

# Dynamically import report.py
spec = importlib.util.spec_from_file_location("report", os.path.join(os.getcwd(), "report.py"))
report = importlib.util.module_from_spec(spec)
sys.modules["report"] = report
spec.loader.exec_module(report)

data = {'Lisa': 85, 'Bart': 72, 'Homer': 91}
result = report.generate_report(data)
print(result)