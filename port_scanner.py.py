import socket
import csv
target = input("Enter your IP address: ")

print("\nScanning started...\n")

report = []
open_count = 0

for port in range(1, 1025):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "Unknown"

        print(f"Port {port} OPEN - Service: {service}")
        report.append(f"Port {port} OPEN - Service: {service}")
        open_count += 1

    sock.close()

print("\nScanning completed!")
print(f"Total Open Ports: {open_count}")

with open("scan_report.txt", "w") as file:
    file.write("\n".join(report))

print("Report saved successfully!")
print("\nScanning completed!")

with open("scan_report.txt", "w") as file:
    file.write("\n".join(report))

print("Report saved successfully!")
with open("scan_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Port", "Service", "Status"])

    for item in report:
        parts = item.split(" - Service: ")
        port = parts[0].replace("Port ", "").replace(" OPEN", "")
        service = parts[1]

        writer.writerow([port, service, "OPEN"])

print("CSV Report saved successfully!")