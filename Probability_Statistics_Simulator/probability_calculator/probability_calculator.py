def calculate_basic_probability():

  print("===============================")
  print("BASIC PROBABILITY CALCULATOR")
  print("===============================")

  fav_outcomes = int(input("Enter the number of favorable outcomes: "))
  total_outcomes = int(input("Enter the number of total outcomes: "))

  if total_outcomes <= 0:
    raise ValueError("Total outcomes must be greater than zero.")

  if fav_outcomes < 0 or fav_outcomes > total_outcomes:
    raise ValueError("Favorable outcomes must be a non-negative integer not exceeding total outcomes.")

  result = fav_outcomes / total_outcomes

  print(f"Probability: {result:.4f}")
  print(f"Percentage: {result * 100:.2f}%")


def complementary_probability():

  print("===============================")
  print("COMPLEMENTARY PROBABILITY CALCULATOR")
  print("===============================")

  prob = float(input("Enter the probability of the event (between 0 and 1): "))

  if prob < 0 or prob > 1:
    raise ValueError("Probability must be between 0 and 1.")

  complementary_prob = 1 - prob

  print(f"Complementary Probability: {complementary_prob:.4f}")
  print(f"Percentage: {complementary_prob * 100:.2f}%")

def calculate_additional_probability():

  print("===============================")
  print("ADDITIONAL PROBABILITY CALCULATOR")
  print("===============================")

  prob_a = float(input("Enter the probability of event A (between 0 and 1): "))
  prob_b = float(input("Enter the probability of event B (between 0 and 1): "))
  prob_a_and_b = float(input("Enter the probability of both events A and B occurring (between 0 and 1): "))

  if not (0 <= prob_a <= 1) or not (0 <= prob_b <= 1) or not (0 <= prob_a_and_b <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  additional_prob = prob_a + prob_b - prob_a_and_b

  print(f"Additional Probability: {additional_prob:.4f}")
  print(f"Percentage: {additional_prob * 100:.2f}%")

def multiplication_rule():

  print("===============================")
  print("MULTIPLICATION RULE CALCULATOR")
  print("===============================")

  prob_a = float(input("Enter the probability of event A (between 0 and 1): "))
  prob_b_given_a = float(input("Enter the probability of event B given A (between 0 and 1): "))

  if not (0 <= prob_a <= 1) or not (0 <= prob_b_given_a <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  multiplication_prob = prob_a * prob_b_given_a

  print(f"Multiplication Rule Probability: {multiplication_prob:.4f}")
  print(f"Percentage: {multiplication_prob * 100:.2f}%")


def calculate_conditional_probability():

  print("===============================")
  print("CONDITIONAL PROBABILITY CALCULATOR")
  print("===============================")

  prob_a_and_b = float(input("Enter the probability of both events A and B occurring (between 0 and 1): "))
  prob_b = float(input("Enter the probability of event B (between 0 and 1): "))

  if not (0 <= prob_a_and_b <= 1) or not (0 <= prob_b <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  if prob_b == 0:
    raise ValueError("Probability of event B cannot be zero for conditional probability calculation.")

  conditional_prob = prob_a_and_b / prob_b

  print(f"Conditional Probability: {conditional_prob:.4f}")
  print(f"Percentage: {conditional_prob * 100:.2f}%")

def calculate_bayes_theorem():

  print("===============================")
  print("BAYES' THEOREM CALCULATOR")
  print("===============================")

  prob_a_given_b = float(input("Enter the probability of event A given B (between 0 and 1): "))
  prob_b = float(input("Enter the probability of event B (between 0 and 1): "))
  prob_a = float(input("Enter the probability of event A (between 0 and 1): "))

  if not (0 <= prob_a_given_b <= 1) or not (0 <= prob_b <= 1) or not (0 <= prob_a <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  if prob_b == 0:
    raise ValueError("Probability of event B cannot be zero for Bayes' theorem calculation.")

  bayes_prob = (prob_a_given_b * prob_b) / prob_a

  print(f"Bayes' Theorem Probability: {bayes_prob:.4f}")
  print(f"Percentage: {bayes_prob * 100:.2f}%")

def independent_events_probability():

  print("===============================")
  print("INDEPENDENT EVENTS PROBABILITY CALCULATOR")
  print("===============================")

  prob_a = float(input("Enter the probability of event A (between 0 and 1): "))
  prob_b = float(input("Enter the probability of event B (between 0 and 1): "))

  if not (0 <= prob_a <= 1) or not (0 <= prob_b <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  independent_prob = prob_a * prob_b

  print(f"Independent Events Probability: {independent_prob:.4f}")
  print(f"Percentage: {independent_prob * 100:.2f}%")

def dependent_events_probability():

  print("===============================")
  print("DEPENDENT EVENTS PROBABILITY CALCULATOR")
  print("===============================")

  prob_a = float(input("Enter the probability of event A (between 0 and 1): "))
  prob_b_given_a = float(input("Enter the probability of event B given A (between 0 and 1): "))

  if not (0 <= prob_a <= 1) or not (0 <= prob_b_given_a <= 1):
    raise ValueError("All probabilities must be between 0 and 1.")

  dependent_prob = prob_a * prob_b_given_a

  print(f"Dependent Events Probability: {dependent_prob:.4f}")
  print(f"Percentage: {dependent_prob * 100:.2f}%")

def main():

  while True:

    print("\n===============================")
    print("PROBABILITY CALCULATOR MENU")
    print("===============================")
    print("1. Basic Probability")
    print("2. Complementary Probability")
    print("3. Additional Probability")
    print("4. Independent Events Probability")
    print("5. Dependent Events Probability")
    print("6. Multiplication Rule")
    print("7. Conditional Probability")
    print("8. Bayes' Theorem")
    print("9. Exit")

    choice = input("Enter your choice (1-9): ")

    match choice:

      case "1":
        calculate_basic_probability()

      case "2":
        complementary_probability()

      case "3":
        calculate_additional_probability()

      case "4":
        independent_events_probability()

      case "5":
        dependent_events_probability()

      case "6":
        multiplication_rule()

      case "7":
        calculate_conditional_probability()

      case "8":
        calculate_bayes_theorem()

      case "9":
        print("Exiting the Probability Calculator.")
        break

      case _:
        print("Invalid choice. Please enter a number between 1 and 7.")

    