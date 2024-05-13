# Kevin Bell
# Homework 5
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework5.py
# 03 - Homework - Binary representation of data. 
# This program displays the binary representation of an integer

def print_binary(the_value):
    # Loop to check each of the 32 bits in the integer value
    for i in range(31, -1, -1):  # Looping from high bits to low
        if ((the_value >> i) & 1) > 0:  # If the bit at position i is one
            print("1 ", end='')  # Print a one followed by a space
        else:  # Otherwise the bit is zero
            print("0 ", end='')  # Print a zero followed by a space
        if i % 4 == 0:  # Add a space every four bits for readability
            print("  ", end='')
    print()  # Print a newline character

def main():
    print("\nWelcome to Kevin Bell's Bitopia program")
    while True:
        # Ask for an integer
        print("Please enter an integer to display the bit representation: ", end='')
        num = int(input())  # Read the integer from the keyboard
        if num == 0:
            break
        print(f"\nThe bit representation of {num} is:")
        print("        ", end='')  # Add initial spaces for alignment
        print_binary(num)  # Display the binary representation of the integer
        print("Enter Zero to quit, any other integer to do it again: ", end='')
    print("\nThanks! Have a great day!!\n")

if __name__ == "__main__":
    main()