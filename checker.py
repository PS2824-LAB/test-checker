# Checks API status codes and counts Pass/Fail
expected = 200
results = [201, 200, 404, 200, 500]
passed = 0
failed = 0

for actual in results:
    if actual == expected:
        passed = passed + 1
    else:
        failed = failed + 1

print("Passed:", passed)
print("Failed:", failed)
