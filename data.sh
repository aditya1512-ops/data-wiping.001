#!/bin/bash

# WARNING: EXTREMELY DESTRUCTIVE - USE WITH CAUTION
# This will completely wipe the entire drive

echo "=== DRIVE WIPING TOOL ==="
echo "LISTING AVAILABLE DRIVES:"
lsblk

read -p "ARE YOU SURE? THIS WILL DESTROY ALL DATA! Type 'YES-WIPE-ALL' to confirm: " confirmation

if [ "$confirmation" != "YES-WIPE-ALL" ]; then
    echo "Operation cancelled."
    exit 1
fi

read -p "Enter target device (e.g., /dev/sda): " target_device

if [ ! -b "$target_device" ]; then
    echo "Device $target_device not found!"
    exit 1
fi

if mount | grep "$target_device" > /dev/null; then
    echo "Device $target_device is mounted! Please unmount it before proceeding."
    exit 1
fi

echo "WARNING: About to wipe $target_device - THIS IS YOUR FINAL WARNING!"
read -p "Type 'CONFIRM-FINAL-WIPE' to proceed: " final_confirmation

if [ "$final_confirmation" != "CONFIRM-FINAL-WIPE" ]; then
    echo "Operation cancelled."
    exit 1
fi

# Securely wipe the drive
echo "Wiping drive securely..."
if ! sudo shred -n 1 -z -v "$target_device"; then
    echo "An error occurred during the wipe process."
    exit 1
fi

echo "Drive wipe completed."
