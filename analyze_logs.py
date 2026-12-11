import json

file = open("/home/adi/var/log/cowrie/cowrie.json", "r")

commands = []
count = {}

for line in file:
    data = json.loads(line)
 
    if data.get("eventid") == "cowrie.command.input":
       command = data.get("input", "")

       if command in count:
          count[command] = count[command] +1
       else:
          count[command] = 1

print("Command Frequency:")

for command in count:
    print(command, ":",count[command], "times")
    print("Total Unique Commands:", len(count))


file.seek(0)

success = 0
failed = 0

for line in file:
    data = json.loads(line)

    if data.get("eventid") == "cowrie.login.success":
        success = success + 1

    elif data.get("eventid") == "cowrie.login.failed":
         failed = failed + 1

print("Successful logins:", success)
print("Failed logins:", failed)

file.seek(0)

ips = []

for line in file:
    data = json.loads(line)

    if data.get("eventid") == "cowrie.session.connect":
       ip = data.get("src_ip", "")

       if ip not in ips:
           ips.append(ip)

print("Source IP Address:")

for ip in ips:
    print(ip)

print("Total unique IPaddresses:", len(ip))

file.seek(0)

connections = 0
closed_sessions = 0

for line in file:
    data = json.loads(line)

    if data.get("eventid") == "cowrie.session.connect":
       connections = connections + 1

    elif data.get("eventid") =="cowrie.session.closed":
         closed_sessions = closed_sessions + 1

print("Total SSH connections:", connections)
print("Total closed sessions:", closed_sessions)

file.seek(0)

failed_ips = []

for line in file:
    data = json.loads(line)

    if data.get("eventid") == "cowrie.login.failed":
       ip = data.get("src_ip", "")

       if ip not in failed_ips:
          failed_ips.append(ip)

print("Failed login source IPs:")

for ip in failed_ips:
    print(ip)

print("Total IPs with failed logins:", len(failed_ips))

file.seek(0)

success_ips = []

for line in file:
    data = json.loads(line)

    if data.get("eventid") == "cowrie.login.success":
       ip = data.get("src_ip", "")

       if ip not in success_ips:
          success_ips.append(ip)

print("Successful login  source IPs:")

for ip in success_ips:
    print(ip)

print("Total IPs with successful logins:", len(success_ips))

file.close()
