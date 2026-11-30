from data import activities


def search_activities(city, category):

    results = []

    for activity in activities:

        if (
            activity["city"].lower() == city.lower()
            and
            activity["category"].lower() == category.lower()
        ):

            results.append(activity)

    return results


if __name__ == "__main__":

    result = search_activities("Goa", "Adventure")

    print("Available Activities:")

    for activity in result:

        print(activity)