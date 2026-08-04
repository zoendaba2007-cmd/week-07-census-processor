import csv


def read_csv(filename):
    provinces = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["population"] = int(row["population"])
                row["area_km2"] = float(row["area_km2"])
                row["gdp_per_capita"] = int(row["gdp_per_capita"])
                provinces.append(row)

        return provinces

    except FileNotFoundError:
        print("Error: sa_census.csv was not found.")
        return []


def view_all(provinces):
    print("\n----- South African Provinces -----\n")

    for p in provinces:
        print(f"Province: {p['name']}")
        print(f"Code: {p['province_code']}")
        print(f"Capital: {p['capital']}")
        print(f"Population: {p['population']:,}")
        print(f"Area: {p['area_km2']:,.0f} km²")
        print(f"Main Language: {p['main_language']}")
        print(f"GDP Per Capita: R{p['gdp_per_capita']:,}")
        print("-" * 40)


def filter_language(provinces):
    language = input("Enter language: ").strip().lower()

    found = False

    print()

    for p in provinces:
        if p["main_language"].lower() == language:
            print(f"{p['name']} - Capital: {p['capital']}")
            found = True

    if not found:
        print("No provinces found.")


def show_stats(provinces):
    total_population = sum(p["population"] for p in provinces)

    average_area = sum(p["area_km2"] for p in provinces) / len(provinces)

    most_populated = max(provinces, key=lambda x: x["population"])
    least_populated = min(provinces, key=lambda x: x["population"])

    density_list = []

    for p in provinces:
        density = p["population"] / p["area_km2"]
        density_list.append((p["name"], density))

    density_list.sort(key=lambda x: x[1], reverse=True)

    print("\n----- Statistics -----")
    print(f"Total Population: {total_population:,}")
    print(f"Average Area: {average_area:,.2f} km²")
    print(f"Most Populated: {most_populated['name']} ({most_populated['population']:,})")
    print(f"Least Populated: {least_populated['name']} ({least_populated['population']:,})")

    print("\nPopulation Density Ranking")

    for i, (name, density) in enumerate(density_list, start=1):
        print(f"{i}. {name} - {density:.2f} people/km²")


def write_report(provinces):
    total_population = sum(p["population"] for p in provinces)

    average_area = sum(p["area_km2"] for p in provinces) / len(provinces)

    most_populated = max(provinces, key=lambda x: x["population"])
    least_populated = min(provinces, key=lambda x: x["population"])

    density_list = []

    for p in provinces:
        density = p["population"] / p["area_km2"]
        density_list.append((p["name"], density))

    density_list.sort(key=lambda x: x[1], reverse=True)

    with open("census_report.txt", "w", encoding="utf-8") as report:

        report.write("South African Census Report\n")
        report.write("=" * 35 + "\n\n")

        report.write(f"Total Population: {total_population:,}\n")
        report.write(f"Average Area: {average_area:,.2f} km²\n")
        report.write(f"Most Populated: {most_populated['name']}\n")
        report.write(f"Least Populated: {least_populated['name']}\n\n")

        report.write("Population Density Ranking\n")

        for i, (name, density) in enumerate(density_list, start=1):
            report.write(f"{i}. {name} - {density:.2f} people/km²\n")

    print("Report saved as census_report.txt")