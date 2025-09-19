print("Choose:", '\n')
print("Press 1 if you want to convert IP to CIDR.")
print("Press 2 if you want to convert CIDR to IP.", '\n')

option = int(input("Your Option: "))
print()

if option == 1:
    ip = []
    for i in range(1, 5):
        ip.append(int(input(f"Input the {i} part in your IP = ")))
    print('\n', "Your IP is = ", ip)

    binary_ip = []
    for i in ip:
        bits = ""
        for j in range(8):
            bits = str(i % 2) + bits
            i = i // 2
        binary_ip.append(bits)

    print("IP converted to CIDR = ", ".".join(binary_ip))

if option == 2:
    print("NOTE: For inputting CIDR each input should contain 8 digits (1/0).")
    cidr = []
    for i in range(1, 5):
        cidr.append(input(f"Input the {i} part in your CIDR = "))
    print('\n', "Your CIDR is = ", cidr)

    ip_decimal = []
    for i in cidr:
        decimal = 0
        power = 7
        for j in i:
            decimal += int(j) * (2 ** power)
            power -= 1
        ip_decimal.append(str(decimal))

    print("CIDR converted to IP = ", ".".join(ip_decimal))