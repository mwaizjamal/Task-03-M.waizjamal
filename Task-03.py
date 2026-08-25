print("=" * 50)
print("             Simple-Recommendation-System")
print("=" * 50)

print("What is your interest and I will recommend you.")
print("e.g Food, Movies, Travelling or Sports")

while True:
    interest = input("Enter your interest: ").lower()

    if interest == "food":
        print("Recommended Food:")
        print("1. Pizza")
        print("2. Burger")

    elif interest == "movies" or interest == "shows":
        print("Recommended Movies:")
        print("1. Spiderman")
        print("2. Harry Potter")
        print("3. Toy Story")

    elif interest == "travelling":
        print("Recommended Travelling Spots:")
        print("1. Disneyland")
        print("2. Dubai")
        print("3. Paris")

    elif interest == "sports":
        print("Recommended Sports:")
        print("1. Football")
        print("2. Cricket")
        print("3. Padel")

    elif interest == "bye" or interest == "exit":
        print("Goodbye! Thanks for using recommendation system.")
        break

    else:
        print("Sorry! I don't have a recommendation for that interest.")