import os
import subprocess
import sys

def list_drives():
    print("=== DRIVE WIPING TOOL ===")
    print("LISTING AVAILABLE DRIVES:")
    subprocess.run(['lsblk'])

def confirm_wipe():
    confirmation = input("ARE YOU SURE? THIS WILL DESTROY ALL DATA! Type 'YES-WIPE-ALL' to confirm: ")
    return confirmation == "YES-WIPE-ALL"

def get_target_device():
    target_device = input("Enter target device (e.g., /dev/sda): ")
    return target_device

def check_device(target_device):
    return os.path.exists(target_device)

def is_mounted(target_device):
    result = subprocess.run(['mount'], capture_output=True, text=True)
    return target_device in result.stdout

def final_confirmation():
    final_confirmation = input("Type 'CONFIRM-FINAL-WIPE' to proceed: ")
    return final_confirmation == "CONFIRM-FINAL-WIPE"

def wipe_drive(target_device):
    print("Wiping drive securely...")
    try:
        subprocess.run(['sudo', 'shred', '-n', '1', '-z', '-v', target_device], check=True)
        print("Drive wipe completed.")
    except subprocess.CalledProcessError:
        print("An error occurred during the wipe process.")

def main():
    list_drives()
    
    if not confirm_wipe():
        print("Operation cancelled.")
        sys.exit(1)

    target_device = get_target_device()

    if not check_device(target_device):
        print(f"Device {target_device} not found!")
        sys.exit(1)

    if is_mounted(target_device):
        print(f"Device {target_device} is mounted! Please unmount it before proceeding.")
        sys.exit(1)

    print(f"WARNING: About to wipe {target_device} - THIS IS YOUR FINAL WARNING!")
    
    if not final_confirmation():
        print("Operation cancelled.")
        sys.exit(1)

    wipe_drive(target_device)

if __name__ == "__main__":
    main()
