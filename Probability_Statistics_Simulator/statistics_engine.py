import math

def main():
    print("Welcome to the Descriptive Statistics Module!")
    data = get_data()

    mean = calculate_mean(data)
    median = calculate_median(data)

    print("\nSTATISTICAL RESULTS:\n")
    print(f"Dataset: {data}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"Mode: {calculate_mode(data)}")
    print(f"Range: {calculate_range(data)}")
    print(f"Variance: {calculate_variance(data)}")
    print(f"Standard Deviation: {calculate_standard_deviation(data)}")

def get_data():

    num_numbers = int(input("Enter how many numbers you want to enter: "))
    data = []

    if num_numbers <= 0:
        raise ValueError("Number of inputs must be greater than zero.")
    
    for _ in range(num_numbers):
        number = float(input("Enter a number: "))
        data.append(number)
    return data

def calculate_mean(data):

    if not data:
        raise ValueError("Data list is empty. Cannot calculate mean.")

    return sum(data) / len(data)

def calculate_median(data):
    if not data:
        raise ValueError("Data list is empty. Cannot calculate median.")
    
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]

def calculate_mode(data):
    if not data:
        raise ValueError("Data list is empty. Cannot calculate mode.")
    
    frequency = {}
    for number in data:
        frequency[number] = frequency.get(number, 0) + 1
    
    max_freq = max(frequency.values())
    modes = [key for key, value in frequency.items() if value == max_freq]
    
    if len(modes) == len(frequency):
        return None  # No mode
    return modes

def calculate_range(data):
    if not data:
        raise ValueError("Data list is empty. Cannot calculate range.")
    
    return max(data) - min(data)

def calculate_variance(data):
    if not data:
        raise ValueError("Data list is empty. Cannot calculate variance.")
    
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)

def calculate_standard_deviation(data):
    if not data:
        raise ValueError("Data list is empty. Cannot calculate standard deviation.")
    
    variance = calculate_variance(data)
    return math.sqrt(variance)



