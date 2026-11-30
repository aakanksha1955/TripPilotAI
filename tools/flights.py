from data import flights


def search_flights(from_city, to_city):

    results = []

    for flight in flights:

        if (
            flight["from"].lower() == from_city.lower()
            and
            flight["to"].lower() == to_city.lower()
        ):

            results.append(flight)

    return results


# Testing the function

if __name__ == "__main__":

    result = search_flights("Mumbai", "Goa")

    print("Available Flights:")

    for flight in result:

        print(flight)