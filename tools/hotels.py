from data import hotels


def search_stays(city, max_price):

    results = []

    for hotel in hotels:

        if (
            hotel["city"].lower() == city.lower()
            and
            hotel["price_per_night"] <= max_price
        ):

            results.append(hotel)

    return results


if __name__ == "__main__":

    result = search_stays("Goa", 2000)

    print("Available Hotels:")

    for hotel in result:

        print(hotel)