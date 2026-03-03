import numpy as np

# ---------- BASIC OPERATIONS ----------

def addition(numbers):
    return np.sum(numbers)

def mean(numbers):
    return np.mean(numbers)

# ---------- AI FUNCTIONS ----------

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def relu(x):
    return np.maximum(0, x)

def mean_squared_error(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

# ---------- USER INPUT ----------

def input_numbers(name):
    print(f"\nEnter values for {name} (example: 1 2 3 4):")
    values = list(map(float, input().split()))
    return np.array(values)

# ---------- MAIN PROGRAM ----------

def run_calculator():
    print("===== AI MATH CALCULATOR =====")

    while True:
        print("\nSelect an operation:")
        print("1. Addition")
        print("2. Mean of numbers")
        print("3. Sigmoid function")
        print("4. ReLU function")
        print("5. Loss function (Mean Squared Error)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            nums = input_numbers("numbers")
            print("Result:", addition(nums))

        elif choice == "2":
            nums = input_numbers("numbers")
            print("Mean:", mean(nums))

        elif choice == "3":
            nums = input_numbers("input")
            print("Sigmoid output:", sigmoid(nums))

        elif choice == "4":
            nums = input_numbers("input")
            print("ReLU output:", relu(nums))

        elif choice == "5":
            y_true = input_numbers("actual values")
            y_pred = input_numbers("predicted values")
            print("Loss (MSE):", mean_squared_error(y_true, y_pred))

        elif choice == "6":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice. Please select 1 to 6.")

# ---------- RUN ----------

run_calculator()