def get_age():
    age_str = input("Enter your age: ").strip()
    if not age_str:
        raise ValueError("No age entered.")
    if age_str[0] in "+-":
        if len(age_str) == 1 or not age_str[1:].isdigit():
            raise ValueError("Age must be an integer without decimals or letters.")
    elif not age_str.isdigit():
        raise ValueError("Age must be an integer without decimals or letters.")

    age = int(age_str)
    if age < 0:
        raise ValueError("Age must be a non-negative integer.")
    return age


def main():
    try:
        age = get_age()
    except ValueError as error:
        print(f"ValueError: {error}")
    else:
        parity = "even" if age % 2 == 0 else "odd"
        print(f"Age {age} is {parity}.")


if __name__ == "__main__":
    main()
