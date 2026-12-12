# -*- coding: utf-8 -*-
"""
Created on Sun Mar  9 22:03:13 2025

@author: sgaut
"""

## Enter Data for Calculator
## Computes: mean, median, mode, range, variance, standard​ deviation, coefficient of variation, and Z Scores 
## Checks for Outliers using Z-Scores
## Describes the shape of the data set

import numpy as np
import statistics as stats
from scipy.stats import skew, anderson

# ANSI color codes for styling output
COLOR_RESET = "\033[0m"
COLOR_BOLD = "\033[1m"
COLOR_YELLOW = "\033[1;33m"
COLOR_CYAN = "\033[1;36m"
COLOR_RED = "\033[1;31m"

def determine_shape(mean_value, median_value, mode_values, data):
    """Determines the shape of the data distribution using skewness and mean-median comparison."""
    skewness = skew(data)  # Use skewness for better shape detection

    # Adjust skewness threshold for better sensitivity
    if skewness < -0.3:
        rule = "Mean < Median < Mode"
        description = "Left-Skewed"
        explanation = "The data is skewed to the left (negatively skewed). Most values are concentrated on the right."
    elif skewness > 0.3:
        rule = "Mean > Median > Mode"
        description = "Right-Skewed"
        explanation = "The data is skewed to the right (positively skewed). Most values are concentrated on the left."
    else:
        # If skewness is within [-0.3, 0.3], check mean vs median
        if mean_value > median_value:
            rule = "Mean > Median"
            description = "Right-Skewed"
            explanation = "The data is slightly skewed to the right. The mean is greater than the median."
        elif mean_value < median_value:
            rule = "Mean < Median"
            description = "Left-Skewed"
            explanation = "The data is slightly skewed to the left. The mean is less than the median."
        else:
            rule = "Mean ≈ Median ≈ Mode"
            description = "Symmetric"
            explanation = "The data is approximately symmetric. The mean, median, and mode are roughly equivalent."

    return description, f"{COLOR_CYAN}{rule}{COLOR_RESET}\n{COLOR_CYAN}{explanation}{COLOR_RESET}"

def assess_normality(data):
    """Evaluates if the data is approximately normally distributed by comparing data characteristics to theoretical properties."""
    mean_value = np.mean(data)
    median_value = np.median(data)
    std_dev = np.std(data)
    data_range = max(data) - min(data)
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)
    IQR = Q3 - Q1

    # Theoretical properties of a normal distribution
    theoretical_IQR = 1.33 * std_dev
    theoretical_range = 6 * std_dev

    # Compare data characteristics to theoretical properties
    is_normal = True
    comparison = []

    # 1. Mean ≈ Median
    if not np.isclose(mean_value, median_value, rtol=0.1):
        is_normal = False
        comparison.append("The mean and median are not approximately equal, which is not expected in a normal distribution.")

    # 2. IQR ≈ 1.33 × σ
    if not np.isclose(IQR, theoretical_IQR, rtol=0.2):
        is_normal = False
        comparison.append(f"The IQR ({IQR:.2f}) is not approximately equal to 1.33 × σ ({theoretical_IQR:.2f}), which is not expected in a normal distribution.")

    # 3. Range ≈ 6 × σ
    if not np.isclose(data_range, theoretical_range, rtol=0.2):
        is_normal = False
        comparison.append(f"The range ({data_range:.2f}) is not approximately equal to 6 × σ ({theoretical_range:.2f}), which is not expected in a normal distribution.")

    # Anderson-Darling test for normality
    result = anderson(data)
    if result.statistic < result.critical_values[2]:  # 5% significance level
        ad_test_result = "Yes"
        ad_reason = "The Anderson-Darling test suggests the data is consistent with a normal distribution."
    else:
        ad_test_result = "No"
        ad_reason = "The Anderson-Darling test suggests the data does not match the properties of a normal distribution."

    # Final assessment
    if is_normal and ad_test_result == "Yes":
        assessment = (
            f"{COLOR_CYAN}Yes{COLOR_RESET}\n"
            f"{COLOR_YELLOW}Reason:{COLOR_RESET} {COLOR_CYAN}The data appears to be approximately normally distributed based on skewness, mean-median comparison, IQR, range, and the Anderson-Darling test.{COLOR_RESET}"
        )
    else:
        assessment = (
            f"{COLOR_CYAN}No{COLOR_RESET}\n"
            f"{COLOR_YELLOW}Reason:{COLOR_RESET} {COLOR_CYAN}The data does not appear to be normally distributed. {' '.join(comparison)} {ad_reason}{COLOR_RESET}"
        )

    return assessment

def compute_statistics(data):
    """
    Computes descriptive statistics and identifies outliers using Z-scores.
    """
    if not data:
        return {"error": f"{COLOR_RED}Data list is empty!{COLOR_RESET}"}

    # a. Mean, Median, Mode
    mean_value = np.mean(data)
    median_value = np.median(data)
    try:
        mode_values = stats.multimode(data)
        mode_output = ", ".join(map(str, mode_values))
    except:
        mode_values = ["No unique mode"]
        mode_output = "No unique mode"

    # b. Range
    data_range = max(data) - min(data)

    # c. Sample Variance and Standard Deviation
    sample_variance = np.var(data, ddof=1)  # Sample variance (divide by n-1)
    sample_std_dev = np.sqrt(sample_variance)  # Sample standard deviation

    # d. Population Variance and Standard Deviation
    population_variance = np.var(data, ddof=0)  # Population variance (divide by N)
    population_std_dev = np.sqrt(population_variance)  # Population standard deviation

    # e. Coefficient of Variation
    coef_var_sample = sample_std_dev / mean_value if mean_value != 0 else float("inf")
    coef_var_population = population_std_dev / mean_value if mean_value != 0 else float("inf")

    # f. Compute Z-scores (using population standard deviation)
    z_scores = [(x - mean_value) / population_std_dev for x in data]
    z_score_table = "\n".join([
        f"X = {COLOR_CYAN}{data[i]:>6}{COLOR_RESET}  |  Z = {COLOR_CYAN}{z_scores[i]:>6.3f}{COLOR_RESET}"
        for i in range(len(data))
    ])

    # g. Outlier detection
    outliers = [data[i] for i in range(len(data)) if abs(z_scores[i]) > 3]
    outlier_message = (
        f"{COLOR_CYAN}{outliers}{COLOR_RESET}" if outliers
        else f"{COLOR_CYAN}No Outliers Detected by Z-score [less than −3.0 or greater than +3.0]{COLOR_RESET}"
    )

    # h. Compute Quartiles and Interquartile Range
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)
    IQR = Q3 - Q1

    # i. Five-number summary
    five_number_summary = {
        "Minimum": min(data),
        "Q1 (First Quartile)": Q1,
        "Median": median_value,
        "Q3 (Third Quartile)": Q3,
        "Maximum": max(data)
    }

    # j. Shape and Normality Assessment
    shape, shape_explanation = determine_shape(mean_value, median_value, mode_values, data)
    normality_assessment = assess_normality(data)

    return {
        "\n"
        "Mean": mean_value,
        "Median": median_value,
        "Mode": mode_output,
        "Range": data_range,
        
        "\n"
        "First Quartile (Q1)": Q1,
        "Third Quartile (Q3)": Q3,
        "Interquartile Range (IQR)": IQR,
        "Five-Number Summary": five_number_summary,
        
        "\n"
        "Sample Statistics": {
            "Mean": mean_value,  # Added mean under Sample Statistics
            "Variance": sample_variance,
            "Standard Deviation": sample_std_dev,
            "Coefficient of Variation": coef_var_sample,
        },
        
        "\n"
        "Population Statistics": {
            "Mean": mean_value,  # Added mean under Population Statistics
            "Variance": population_variance,
            "Standard Deviation": population_std_dev,
            "Coefficient of Variation": coef_var_population,
        },
        
        "\n"
        "Z-Score": z_score_table,
        "Outliers": outlier_message,
        
        "\n"
        "Data Shape": shape,
        "Explanation": shape_explanation,
        "Normality Assessment": normality_assessment,
    }

# Main execution
if __name__ == "__main__":
    print(f"{COLOR_BOLD}📊 Welcome to the Statistics Calculator!{COLOR_RESET}")
    
    data = list(map(float, input(f"🔢 Enter numbers (comma-separated): ").split(",")))
    results = compute_statistics(data)

    print(f"\n{COLOR_BOLD}📊 Statistical Analysis Results:{COLOR_RESET}")
    for key, value in results.items():
        if key in ["Five-Number Summary", "Sample Statistics", "Population Statistics"]:
            print(f"{COLOR_YELLOW}{key}:{COLOR_RESET}")
            for sub_key, sub_value in value.items():
                print(f"  {COLOR_CYAN}{sub_key}:{COLOR_RESET} {sub_value}")
        else:
            print(f"{COLOR_YELLOW}{key}:{COLOR_RESET} {value}" if key.endswith("Z-Score") else f"{COLOR_YELLOW}{key}:{COLOR_RESET} {value}")