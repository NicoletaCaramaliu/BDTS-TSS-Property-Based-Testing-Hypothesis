# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/


from src.password_validator import valideaza_parola

print(valideaza_parola("Abcdef12!"))
print(valideaza_parola("abcdef12!"))
print(valideaza_parola("Abcd12!"))
print(valideaza_parola("Abc def12!"))
