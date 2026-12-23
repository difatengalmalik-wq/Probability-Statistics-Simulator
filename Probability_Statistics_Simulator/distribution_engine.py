def bernoulli_distribution():

    print("\n--- BERNOULLI DISTRIBUTION ---")

    p = float(input("Enter probability of success (0-1): "))

    if p < 0 or p > 1:
        print("Error: Probability must be between 0 and 1.")
        return

    probability_success = p
    probability_failure = 1 - p

    expected_value = p

    variance = p * (1 - p)

    print("\nBERNOULLI DISTRIBUTION RESULTS")
    print(f"Probability of Success: {probability_success:.4f}")
    print(f"Probability of Failure: {probability_failure:.4f}")
    print(f"Expected Value: {expected_value:.4f}")
    print(f"Variance: {variance:.4f}")
