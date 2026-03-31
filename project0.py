# project0.py

# Starter code for project 0 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# NAME Rachel Ruan
# EMAIL chenyunr@uci.edu
# STUDENT ID 33917192

def square(height):
    if height <= 0:
        return ""
    else:
        final = ""
        s = ""
        for i in range(height):
            s = f'+-+\n{2*i*" "}| |\n{2*i*" "}+-'
            final = final + s
    return f'{final}+\n'

def main():
    height = int(input("Enter the height of the square: "))
    print(square(height))

if __name__ == "__main__":
    main()
