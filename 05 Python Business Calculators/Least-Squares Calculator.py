# -*- coding: utf-8 -*-
"""
Created on Wed Mar 12 18:26:20 2025

@author: sgaut
"""

# Python script to calculate regression coefficients (b0 and b1) and predict franchise value
# User inputs data points using a delimiter (e.g., comma, space)

# Function to input data using a delimiter
def input_data():
    # Input X values
    X_input = input("Enter the values for X (Annual Revenue in millions of dollars), separated by a delimiter (e.g., comma, space): ")
    delimiter = input("Enter the delimiter used (e.g., ',', ' '): ")
    
    # Split the input string into a list of values
    X = [float(x) for x in X_input.split(delimiter)]
    
    # Input Y values
    Y_input = input("Enter the values for Y (Franchise Value in millions of dollars), separated by the same delimiter: ")
    Y = [float(y) for y in Y_input.split(delimiter)]
    
    # Check if X and Y have the same number of data points
    if len(X) != len(Y):
        raise ValueError("X and Y must have the same number of data points.")
    
    return X, Y

# Function to calculate regression coefficients
def calculate_regression(X, Y):
    n = len(X)  # Automatically calculate n
    sum_X = sum(X)
    sum_Y = sum(Y)
    sum_XY = sum(x * y for x, y in zip(X, Y))
    sum_X2 = sum(x ** 2 for x in X)
    
    # Calculate SSXY and SSX
    SSXY = sum_XY - (sum_X * sum_Y) / n
    SSX = sum_X2 - (sum_X ** 2) / n
    
    # Calculate slope (b1) and intercept (b0)
    b1 = SSXY / SSX
    mean_X = sum_X / n
    mean_Y = sum_Y / n
    b0 = mean_Y - b1 * mean_X
    
    return b0, b1

# Function to predict franchise value
def predict_franchise_value(b0, b1, X_value):
    return b0 + b1 * X_value

# Main function
def main():
    # Ask if the user wants to calculate regression coefficients
    calculate_regression_coeffs = input("Do you want to calculate regression coefficients? (yes/no): ").lower()
    
    if calculate_regression_coeffs == 'yes':
        # Input data for regression
        X, Y = input_data()
        
        # Calculate regression coefficients
        b0, b1 = calculate_regression(X, Y)
        
        # Display results
        print("\nRegression Results:")
        print(f"Slope (b1): {b1:.2f}")
        print(f"Intercept (b0): {b0:.2f}")
        print(f"Regression Equation: Ŷ = {b0:.2f} + {b1:.2f}X")
    else:
        # Skip regression inputs and ask for b0 and b1 directly
        b0 = float(input("Enter the intercept (b0): "))
        b1 = float(input("Enter the slope (b1): "))
    
    # Predict franchise value for a given annual revenue
    X_value = float(input("\nEnter the annual revenue (in millions of dollars) to predict franchise value: "))
    predicted_value = predict_franchise_value(b0, b1, X_value)
    print(f"Predicted Franchise Value for ${X_value} million annual revenue: ${predicted_value:.2f} million")

# Run the script
if __name__ == "__main__":
    main()