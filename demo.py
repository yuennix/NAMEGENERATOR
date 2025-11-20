#!/usr/bin/env python
"""
Interactive demo for the Names random name generator
"""
import names
import time

def main():
    print("=" * 60)
    print("Welcome to the Random Names Generator!")
    print("=" * 60)
    print("\nThis tool generates random names using 1990 US Census data.")
    print("\nAvailable commands:")
    print("  1 - Generate random full name")
    print("  2 - Generate random male name")
    print("  3 - Generate random female name")
    print("  4 - Generate random first name")
    print("  5 - Generate random last name")
    print("  q - Quit")
    print("\n" + "=" * 60)
    
    while True:
        print("\nEnter your choice (or 'q' to quit): ", end='', flush=True)
        choice = input().strip().lower()
        
        if choice == 'q':
            print("\nThanks for using the Random Names Generator!")
            break
        elif choice == '1':
            print(f"Random full name: {names.get_full_name()}")
        elif choice == '2':
            print(f"Random male name: {names.get_full_name(gender='male')}")
        elif choice == '3':
            print(f"Random female name: {names.get_full_name(gender='female')}")
        elif choice == '4':
            print(f"Random first name: {names.get_first_name()}")
        elif choice == '5':
            print(f"Random last name: {names.get_last_name()}")
        else:
            print("Invalid choice. Please enter 1-5 or 'q'.")

if __name__ == "__main__":
    main()
