def main():
    first_name = input("Enter your name: ").strip().title()
    last_name = input("Enter your last name: ").strip().title()
    age = input("Enter your age: ").strip()

    if not age.isdecimal():
        print("Age must be a number.")
        return

    country = input('Which country do you reside in?: ').strip().title()
    favorite_hobby = input('Which hobby are you most passionate about?: ').strip().title()
    favorite_color = input('What is your favorite color?: ').strip().capitalize()
    bio_title = "PERSONAL BIO CARD"
    border_separator = '=' * len(bio_title)
    print()
    print(border_separator)
    print(bio_title)
    print(border_separator)
    print(f"Name: {first_name} {last_name}")
    print(f"Age: {age}")
    print(f"Country: {country}")
    print(f"Hobby: {favorite_hobby}")
    print(f"Favorite Color: {favorite_color}")
    print(border_separator)

if __name__ == "__main__":
    main()
        



    





