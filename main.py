# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hello, {name}')  # Press F9 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    avi = input('Enter your name: ')
    print_hi(avi)
    print(f'Let my Jetix Go!')
    print(
        "Which Show do you like?\n"
        "Balagan? press 1\n"
        "Komi Komi? press 2\n"
        "Gor and Oach? press 3\n"
        "Balagan to Eilat? press 4"
    )
    num = input('Enter a number: ')
    if(num == '1'):
        print('Well Done')
    elif(num == '2'):
        print('Well Done')
    elif(num == '3'):
        print('Well Done')
    elif(num == '4'):
        print('Well Done')
    else:
        print('try again next time')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
