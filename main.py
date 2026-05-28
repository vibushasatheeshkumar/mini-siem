failed_count = 0

with open("logs.txt", "r") as file:

    for line in file:

        if "FAILED_LOGIN" in line:
            failed_count += 1

if failed_count >= 5:
    print("ALERT: Brute force attack detected!")
