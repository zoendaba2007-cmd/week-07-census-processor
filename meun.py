from census_processor import (
    read_csv,
    view_all,
    filter_language,
    show_stats,
    write_report
)


def menu():
    provinces = read_csv("sa_census.csv")

    if not provinces:
        return

    while True:
        print("\n===== SA Census Menu =====")
        print("1. View All")
        print("2. Filter by Language")
        print("3. Stats")
        print("4. Write Report")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_all(provinces)

        elif choice == "2":
            filter_language(provinces)

        elif choice == "3":
            show_stats(provinces)

        elif choice == "4":
            write_report(provinces)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid menu choice. Please try again.")


menu()