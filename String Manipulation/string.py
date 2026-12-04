def sanitize_logs(messages: list):
    ascii_converted = []

    for i in messages:
        ascii_converted.append(ascii(i))

    return ascii_converted

#print(sanitize_logs(["Hello", "System online"]))
#print(sanitize_logs(["Café", "你好", "😀"]))
#print(sanitize_logs(["CPU", 75, True, None]))
#print(sanitize_logs([]))