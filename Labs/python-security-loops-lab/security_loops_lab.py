"""Python security loops practice lab.

This script demonstrates for loops, while loops, list membership checks,
conditional logic, break, and simple employee ID generation.

Run with: python security_loops_lab.py
"""


def task_1_fixed_connection_attempts():
    print("\nTASK 1: Three connection messages")
    for i in range(3):
        print("Connection could not be established.")


def task_2_variable_connection_attempts():
    print("\nTASK 2: Configurable connection attempts")
    connection_attempts = 5  # Change this positive integer to test other values.
    for i in range(connection_attempts):
        print("Connection could not be established.")


def task_3_while_connection_attempts():
    print("\nTASK 3: Connection messages with a while loop")
    connection_attempts = 0
    while connection_attempts < 3:
        print("Connection could not be established.")
        connection_attempts = connection_attempts + 1


def task_4_display_attempted_ip_addresses():
    print("\nTASK 4: Display attempted IP addresses")
    ip_addresses = [
        "192.168.142.245",
        "192.168.109.50",
        "192.168.86.232",
        "192.168.131.147",
        "192.168.205.12",
        "192.168.200.48",
    ]
    for i in ip_addresses:
        print(i)


def task_5_check_all_ip_addresses():
    print("\nTASK 5: Check every IP address against the allow list")
    allow_list = [
        "192.168.243.140",
        "192.168.205.12",
        "192.168.151.162",
        "192.168.178.71",
        "192.168.86.232",
        "192.168.3.24",
        "192.168.170.243",
        "192.168.119.173",
    ]
    ip_addresses = [
        "192.168.142.245",
        "192.168.109.50",
        "192.168.86.232",
        "192.168.131.147",
        "192.168.205.12",
        "192.168.200.48",
    ]

    for i in ip_addresses:
        if i in allow_list:
            print(f"{i}: IP address is allowed")
        else:
            print(f"{i}: IP address is not allowed")


def task_6_stop_at_first_unallowed_ip():
    print("\nTASK 6: Stop at the first IP address outside the allow list")
    allow_list = [
        "192.168.243.140",
        "192.168.205.12",
        "192.168.151.162",
        "192.168.178.71",
        "192.168.86.232",
        "192.168.3.24",
        "192.168.170.243",
        "192.168.119.173",
    ]
    ip_addresses = [
        "192.168.142.245",
        "192.168.109.50",
        "192.168.86.232",
        "192.168.131.147",
        "192.168.205.12",
        "192.168.200.48",
    ]

    for i in ip_addresses:
        if i in allow_list:
            print(f"{i}: IP address is allowed")
        else:
            print(
                f"{i}: IP address is not allowed. "
                "Further investigation of login activity required"
            )
            break


def task_7_generate_employee_ids():
    print("\nTASK 7: Generate Sales employee IDs")
    i = 5000
    while i <= 5150:
        print(i)
        i = i + 5


def task_8_generate_employee_ids_with_alert():
    print("\nTASK 8: Generate IDs and display the remaining-ID alert")
    i = 5000
    while i <= 5150:
        print(i)
        if i == 5100:
            print("Only 10 valid employee ids remaining")
        i = i + 5


if __name__ == "__main__":
    task_1_fixed_connection_attempts()
    task_2_variable_connection_attempts()
    task_3_while_connection_attempts()
    task_4_display_attempted_ip_addresses()
    task_5_check_all_ip_addresses()
    task_6_stop_at_first_unallowed_ip()
    task_7_generate_employee_ids()
    task_8_generate_employee_ids_with_alert()
