import os
import platform
import time
from datetime import datetime

os_name = platform.system()

#============================== LINUX SECTION ==============================
if os_name == "Linux":

    print("Running Linux Compliance Auditor\n")

    #-----------------------OS_Version----------------------
    os_version = os.popen("cat /etc/*release | grep -iw VERSION | cut -c 10-16").read()
    print(f"The OS version is: {os_version}")

    #----------------------Kernel Version---------------------
    kernel_release = platform.release()
    kernel_version = platform.version()
    print(f"The Kernel release is: {kernel_release} and Kernel version is: {kernel_version}")

    #-----------------------Packages list (BASELINE)----------------------
    total_packages_list = int(os.popen("apt list --installed | wc -l").read().strip())
    automatic_packages_installed = os.popen(
        "apt list --installed | grep automatic | wc -l"
    ).read()

    print(f"The total available packages are: {total_packages_list}")
    print(f"The Packages that are automatically installed are: {automatic_packages_installed}")

    #----------------------Services list (BASELINE)-----------------------
    services_files = int(
        os.popen("systemctl list-unit-files --type service | wc -l").read().strip()
    )
    running_services = os.popen(
        "systemctl list-units --state running | wc -l"
    ).read()

    print(f"The services files are: {services_files}")
    print(f"The running services are: {running_services}")

    print("\nMonitoring started for package and service changes...\n")

    #====================== WHILE LOOP ======================

    #An Advice about using the while loop is given at the end of the program
    while True:

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        #-----------------------Packages Monitoring----------------------
        current_packages_list = int(
            os.popen("apt list --installed | wc -l").read().strip()
        )

        if current_packages_list != total_packages_list:
            print(f"[ALERT] {current_time} Package count changed")
            print(f"Old count: {total_packages_list}")
            print(f"New count: {current_packages_list}")
            total_packages_list = current_packages_list

        #-----------------------Services Monitoring----------------------
        current_services_files = int(
            os.popen("systemctl list-unit-files --type service | wc -l").read().strip()
        )

        if current_services_files != services_files:
            print(f"[ALERT] {current_time} Service files count changed")
            print(f"Old count: {services_files}")
            print(f"New count: {current_services_files}")
            services_files = current_services_files

        #-----------------------Firewall----------------------
        firewall_rules = os.popen("sudo iptables -L -n -v").read()
        print("Firewall rules checked")

        #-----------------------Open Ports----------------------
        port_listening = os.popen("ss -tulnp").read()
        print("Open ports checked")

        #----------------------Users Audit-------------------
        users_accounts = os.popen(
            "cat /etc/passwd | awk -F: '$7 ~ /bash|sh/ {print$1}'"
        ).read().splitlines()

        for users in users_accounts:
            ids = os.popen(f"id {users}").read()
            print(f"Regular Accounts users and ids are: {ids}")

        system_accounts = os.popen(
            "cat /etc/passwd | awk -F: '$7 ~ /usr|sbin|nologin/ {print$1}'"
        ).read()

        print(f"The system accounts with nologin are: {system_accounts}")

        #------------------------Sudo Privileges---------------------
        privileges = os.popen("getent group sudo").read()
        print(f"The user which has sudo privileges: {privileges}")

        print("-" * 60)
        time.sleep(300)


#============================== WINDOWS SECTION ==============================
elif os_name == "Windows":

    print("Running Windows Compliance Auditor\n")

    #-----------------------OS_Version----------------------
    os_version = os.popen("ver").read()
    print(f"The OS version is: {os_version}")

    #----------------------Kernel / Build---------------------
    kernel_release = platform.release()
    kernel_version = platform.version()
    print(f"The Kernel release is: {kernel_release} and Kernel version is: {kernel_version}")

    #-----------------------Installed Programs (BASELINE)----------------------
    total_programs = int(
        os.popen(
            'powershell "Get-ItemProperty HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\* '
            '| Measure-Object | Select -ExpandProperty Count"'
        ).read().strip()
    )

    print(f"The total installed programs are: {total_programs}")

    #-----------------------Services list (BASELINE)----------------------
    services_files = int(
        os.popen(
            'powershell "Get-Service | Measure-Object | Select -ExpandProperty Count"'
        ).read().strip()
    )

    running_services = int(
        os.popen(
            'powershell "Get-Service | Where-Object {$_.Status -eq \'Running\'} '
            '| Measure-Object | Select -ExpandProperty Count"'
        ).read().strip()
    )

    print(f"The services files are: {services_files}")
    print(f"The running services are: {running_services}")

    print("\nMonitoring started for program and service changes...\n")

    #====================== WHILE LOOP ======================
    while True:

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        #-----------------------Programs Monitoring----------------------
        current_programs = int(
            os.popen(
                'powershell "Get-ItemProperty HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\* '
                '| Measure-Object | Select -ExpandProperty Count"'
            ).read().strip()
        )

        if current_programs != total_programs:
            print(f"[ALERT] {current_time} Installed programs count changed")
            print(f"Old count: {total_programs}")
            print(f"New count: {current_programs}")
            total_programs = current_programs

        #-----------------------Services Monitoring----------------------
        current_services_files = int(
            os.popen(
                'powershell "Get-Service | Measure-Object | Select -ExpandProperty Count"'
            ).read().strip()
        )

        if current_services_files != services_files:
            print(f"[ALERT] {current_time} Service count changed")
            print(f"Old count: {services_files}")
            print(f"New count: {current_services_files}")
            services_files = current_services_files

        #-----------------------Firewall----------------------
        firewall_rules = os.popen(
            "netsh advfirewall firewall show rule name=all"
        ).read()
        print("Firewall rules checked")

        #-----------------------Open Ports----------------------
        open_ports = os.popen("netstat -ano").read()
        print("Open ports checked")

        #----------------------Users Audit-------------------
        users_accounts = os.popen("net user").read()
        print(f"Local user accounts:\n{users_accounts}")

        #------------------------Admin Privileges---------------------
        admin_users = os.popen(
            'powershell "Get-LocalGroupMember Administrators"'
        ).read()
        print(f"The users which have Administrator privileges:\n{admin_users}")

        print("-" * 60)
        time.sleep(300)


"""Note: This script can be used in two different ways depending on the environment.

1) Server / Continuous Monitoring:
   - Use the `while True` loop with `time.sleep()`
   - Suitable for long-running servers where continuous
     configuration drift monitoring is required.

2) Cron / Scheduled Execution:
   - Remove the `while True` loop and `time.sleep()`
   - Run the script via cron or Task Scheduler
   - The script should execute once and exit cleanly.

Do NOT use cron and `while True` together, as this can
spawn multiple processes and cause resource issues.
"""