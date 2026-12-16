def get_data():

    num_numbers = int(input("Enter how many numbers you want to enter: "))
    data = []
    for _ in range(num_numbers):
        number = float(input("Enter a number: "))
        data.append(number)
    return data

def calculate_mean(data):
    return sum(data) / len(data)

def calculate_median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]



