log = "ERROR:2026-06-17:UserLogin:ChrisDev123:FAILED"

log_parts = log.split(":")
log_level = log_parts[0].upper()
date = log_parts[1]
event_type = log_parts[2]
username = log_parts[3]
status = log_parts[4].upper()
is_error = log_level == "ERROR"
is_failed = status == "FAILED"
username_length = len(username)

print(f"Log Level: {log_level}")
print(f"Date: {date}")
print(f"Event: {event_type}")
print(f"Username: {username}")
print(f"Username Length: {username_length}")
print(f"Status: {status}")
print(f"Is Error: {is_error}")
print(f"Is Failed: {is_failed}")

