while True:

    print("==================================")
    print("PROBABILITY AND STATISTICS SIMULATOR")
    print("==================================")

    print("1. Descriptive Statistics")
    print("2. Probability Calculator")
    print("3. Probability Distributions")
    print("4. Random Simulations")
    print("5. Data Visualization")
    print("6. Exit")

    program_choice = input("Enter your choice (1-6): ")

    match program_choice:

        case "1":
            print("Opening Descriptive Statistics...")

            import statistics_engine
            statistics_engine.main()


        case "2":
            print("Opening Probability Calculator...")

            from probability_calculator import probability_calculator
            probability_calculator.main()

        case "3":
            print("Opening Probability Distributions...")
            import distribution_engine
            distribution_engine.bernoulli_distribution()
            
        case "4":
            print("Opening Random Simulations...")

        case "5":
            print("Opening Data Visualization...")

        case "6":
            print("Exiting the program. Goodbye!")
            break

        case _:
            print("Invalid choice. Please enter a number between 1 and 6.")