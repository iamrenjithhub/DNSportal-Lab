import subprocess


def add_dns(hostname, ip):

    update_commands = f"""
server 127.0.0.1
zone ren.test
update add {hostname}.ren.test 60 A {ip}
show
send
"""

    result = subprocess.run(
        ["nsupdate"],
        input=update_commands,
        text=True,
        capture_output=True
    )

    print("\nSTDOUT:\n", result.stdout)
    print("\nSTDERR:\n", result.stderr)

    return result.stdout


def delete_dns(hostname):

    update_commands = f"""
server 127.0.0.1
zone ren.test
update delete {hostname}.ren.test A
show
send
"""

    result = subprocess.run(
        ["nsupdate"],
        input=update_commands,
        text=True,
        capture_output=True
    )

    print("\nSTDOUT:\n", result.stdout)
    print("\nSTDERR:\n", result.stderr)

    return result.stdout