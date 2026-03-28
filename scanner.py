import nmap
import datetime

def scan_target(target, ports, scan_type):
    nm = nmap.PortScanner()

    try:
        if scan_type == "TCP":
            nm.scan(hosts=target, ports=ports)
        elif scan_type == "SYN":
            nm.scan(hosts=target, ports=ports, arguments='-sS')
        elif scan_type == "Version":
            nm.scan(hosts=target, ports=ports, arguments='-sV')
    except Exception as e:
        return f"Scan error: {str(e)}"

    result = ""

    if not nm.all_hosts():
        return "No hosts found. Check target or network."

    result += "=" * 50 + "\n"
    result += f"Scan Time: {datetime.datetime.now()}\n"
    result += "=" * 50 + "\n"

    for host in nm.all_hosts():
        result += "\nHOST INFORMATION\n"
        result += f"IP: {host}\n"
        result += f"State: {nm[host].state()}\n"

        for proto in nm[host].all_protocols():
            result += f"\nPROTOCOL: {proto.upper()}\n"

            ports_list = list(nm[host][proto].keys())
            ports_list.sort()

            for port in ports_list:
                state = nm[host][proto][port]['state']
                result += f"\nPort {port} -> {state}"

                if state == "open":
                    if port == 21:
                        result += " (FTP - Insecure)"
                    elif port == 23:
                        result += " (Telnet - Very Insecure)"
                    elif port == 80:
                        result += " (HTTP - Not Secure)"
                    elif port == 443:
                        result += " (HTTPS - Secure)"
                    elif port == 22:
                        result += " (SSH - Secure Remote Access)"

    result += "\n\nScan Completed.\n"
    return result