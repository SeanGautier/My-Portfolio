# -*- coding: utf-8 -*-
"""
Created on Wed Oct  1 10:41:12 2025

@author: sgaut
"""

"""
UNFINISHED PROJECT

1. Add another option in the menu for Supply and Demand LP Model
2. Make the inputs more user friendly (Make a UI for this program)
3. 

"""





"""
Linear Programming Solver with Intuitive Variable Mapping

This program provides a comprehensive linear programming (LP) solver with an intuitive
interface that bridges user-friendly variable names with mathematical notation. It
solves optimization problems using the simplex method via SciPy's linprog function.

Key Features:
- User-defined meaningful variable names (e.g., 'corn', 'wheat', 'labor')
- Automatic mapping to internal letter variables (a, b, c, ...) for clean mathematical display
- Support for maximization and minimization problems
- Handles three constraint types: ≤, ≥, and =
- Comprehensive error handling and input validation
- Detailed formulation display with variable mapping
- File export capability for saving problem formulations

Mathematical Capabilities:
- Solves standard form linear programs: Maximize/Minimize cᵀx subject to Ax ≤ b, x ≥ 0
- Handles equality constraints (Ax = b) and inequality constraints (Ax ≤ b, Ax ≥ b)
- Uses the HiGHS solver which is robust for both small and large-scale problems
- Provides detailed solution status including infeasibility and unboundedness detection

Input Requirements:
- Variables: Users define meaningful names for decision variables
- Objective: Linear function coefficients for each variable
- Constraints: Linear inequalities/equalities with coefficients and right-hand sides
- All variables are non-negative by default (can be modified via bounds)

How It Works:
1. Variable Mapping: User-defined names are mapped to internal letters (a, b, c, ...)
2. Problem Formulation: Converts user inputs to standard LP form for SciPy
3. Solver Execution: Uses scipy.optimize.linprog with HiGHS method
4. Solution Mapping: Converts results back to user-defined variable names
5. Display: Shows both mathematical formulation and practical interpretation

Example Usage:
  Variables: corn, wheat
  Objective: Maximize 3*corn + 2*wheat
  Constraints: 
    2*corn + wheat ≤ 100 (material)
    corn + wheat ≤ 80   (labor)
    corn ≤ 40           (market limit)

Internal Representation:
  a = corn, b = wheat
  Maximize Z = 3a + 2b
  Subject to:
    2a + b ≤ 100
    a + b ≤ 80  
    a ≤ 40

The solver finds optimal values for all variables and the maximum objective value.
"""




import numpy as np
from scipy.optimize import linprog
import string

def generate_variable_names(count):
    """Generate letter-based variable names: a, b, c, ... z, aa, ab, ac, ..."""
    if count <= 0:
        return []
    
    variables = []
    letters = string.ascii_lowercase
    
    # Single letter variables (a-z)
    for i in range(min(count, 26)):
        variables.append(letters[i])
    
    # Double letter variables (aa, ab, ac, ...) if needed
    if count > 26:
        for first_letter in letters:
            for second_letter in letters:
                if len(variables) >= count:
                    return variables
                variables.append(first_letter + second_letter)
    
    return variables[:count]

def solve_lp(objective, constraints, bounds=None, maximize=True):
    """Solve a general LP using scipy.optimize.linprog"""
    # Input validation
    if not objective:
        raise ValueError("Objective function cannot be empty")
    
    vars_list = list(objective.keys())
    n = len(vars_list)
    
    if n == 0:
        raise ValueError("No variables in objective function")

    # Objective
    c = np.array([objective[v] for v in vars_list], dtype=float)
    if maximize:
        c = -c  # linprog minimizes

    # Constraints
    A_ub, b_ub, A_eq, b_eq = [], [], [], []
    for con in constraints:
        coeffs = np.array([con["coeffs"].get(v, 0) for v in vars_list], dtype=float)
        if con["sense"] == "<=":
            A_ub.append(coeffs)
            b_ub.append(con["rhs"])
        elif con["sense"] == ">=":
            A_ub.append(-coeffs)
            b_ub.append(-con["rhs"])
        elif con["sense"] == "=":
            A_eq.append(coeffs)
            b_eq.append(con["rhs"])
        else:
            raise ValueError("sense must be <=, >=, or =")

    # Bounds
    if bounds is None:
        bounds = {v: (0, None) for v in vars_list}
    bounds_list = [bounds.get(v, (0, None)) for v in vars_list]

    # Solve with error handling
    try:
        res = linprog(
            c,
            A_ub=np.array(A_ub) if A_ub else None,
            b_ub=np.array(b_ub) if b_ub else None,
            A_eq=np.array(A_eq) if A_eq else None,
            b_eq=np.array(b_eq) if b_eq else None,
            bounds=bounds_list,
            method="highs"
        )
        
        success = res.success
        status_code = res.status
        status_message = res.message
        
        # Enhanced status mapping
        status_map = {
            0: "Optimization terminated successfully",
            1: "Iteration limit reached", 
            2: "Problem appears to be infeasible",
            3: "Problem appears to be unbounded",
            4: "Numerical difficulties encountered"
        }
        
        detailed_status = status_map.get(status_code, res.message)
        
    except Exception as e:
        return {
            "status": f"Error: {str(e)}",
            "status_code": -1,
            "objective": None,
            "vars": {},
            "success": False,
            "vars_list": vars_list,
            "objective_coeffs": objective,
            "constraints": constraints,
            "maximize": maximize
        }

    return {
        "status": detailed_status,
        "status_code": status_code,
        "objective": -res.fun if maximize and res.fun is not None else res.fun,
        "vars": {vars_list[i]: res.x[i] for i in range(n)} if res.x is not None else {},
        "success": success,
        "vars_list": vars_list,
        "objective_coeffs": objective,
        "constraints": constraints,
        "maximize": maximize
    }

def print_formulation(result, var_mapping):
    """Pretty-print the LP formulation"""
    vars_list = result["vars_list"]
    obj = result["objective_coeffs"]
    maximize = result["maximize"]

    # Objective - format nicely
    obj_terms = []
    for v, coef in obj.items():
        if coef == 0:
            continue
        elif coef == 1:
            obj_terms.append(v)
        elif coef == -1:
            obj_terms.append(f"-{v}")
        else:
            obj_terms.append(f"{coef:.2f}*{v}".rstrip('0').rstrip('.'))
    
    obj_str = " + ".join(obj_terms).replace("+ -", "- ")
    
    print("=" * 70)
    print("                  LINEAR PROGRAMMING MODEL")
    print("=" * 70)
    print(f"Objective: {'Maximize' if maximize else 'Minimize'} Z = {obj_str}")

    # Constraints - format nicely
    print("\nSubject to:")
    for i, c in enumerate(result["constraints"]):
        constraint_terms = []
        for v, coef in c["coeffs"].items():
            if coef == 0:
                continue
            elif coef == 1:
                constraint_terms.append(v)
            elif coef == -1:
                constraint_terms.append(f"-{v}")
            else:
                constraint_terms.append(f"{coef:.2f}*{v}".rstrip('0').rstrip('.'))
        
        if not constraint_terms:
            constraint_str = "0"
        else:
            constraint_str = " + ".join(constraint_terms).replace("+ -", "- ")
        
        print(f"   ({chr(97+i)})  {constraint_str} {c['sense']} {c['rhs']}")

    # Bounds
    print("\nBounds:")
    bounds_line = "   " + ", ".join(f"{v} ≥ 0" for v in vars_list)
    print(bounds_line)
    
    # Variable mapping
    print("\nVariable Definitions:")
    for letter, user_name in var_mapping.items():
        print(f"   {letter} = {user_name}")
    
    print("-" * 70)

def print_solution(result, var_mapping):
    """Pretty-print the solution"""
    print("=" * 70)
    print("                            SOLUTION")
    print("=" * 70)
    
    if not result.get("success", False):
        print("Status: ERROR -", result["status"])
        print("No optimal solution found.")
        print("-" * 70)
        return
        
    if "infeasible" in result["status"].lower():
        print("Status:", result["status"])
        print("The problem has no feasible solution.")
    elif "unbounded" in result["status"].lower():
        print("Status:", result["status"])
        print("The problem is unbounded.")
    else:
        print("Status:", result["status"])
        
    if result["objective"] is not None and result.get("success", False):
        print(f"\nOptimal Objective Value: {result['objective']:.6f}")
        print("\nVariable assignments:")
        for v, val in result["vars"].items():
            user_name = var_mapping.get(v, v)
            print(f"   {v} ({user_name}) = {val:.6f}")
    else:
        print("\nNo objective value computed.")
    print("-" * 70)

def validate_constraint_sense(sense):
    """Validate constraint inequality direction"""
    valid_senses = {"<=", ">=", "="}
    if sense not in valid_senses:
        raise ValueError(f"Invalid constraint sense: {sense}. Must be one of {valid_senses}")
    return sense

def get_float_input(prompt, default=0.0):
    """Safely get float input with error handling"""
    while True:
        try:
            value = input(prompt).strip()
            if not value and default is not None:
                return default
            return float(value)
        except ValueError:
            print("Please enter a valid number.")

def get_int_input(prompt):
    """Safely get integer input with error handling"""
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                print("Please enter a number.")
                continue
            return int(value)
        except ValueError:
            print("Please enter a valid integer.")

def save_formulation(result, filename, var_mapping):
    """Save LP formulation to a file"""
    try:
        with open(filename, 'w') as f:
            f.write(f"# Linear Programming Formulation\n\n")
            f.write(f"Objective: {'Maximize' if result['maximize'] else 'Minimize'} Z = ")
            obj_terms = []
            for v, coef in result['objective_coeffs'].items():
                if coef == 1:
                    obj_terms.append(v)
                elif coef == -1:
                    obj_terms.append(f"-{v}")
                else:
                    obj_terms.append(f"{coef}*{v}")
            f.write(" + ".join(obj_terms).replace("+ -", "- ") + "\n\n")
            f.write("Subject to:\n")
            for i, c in enumerate(result['constraints']):
                constraint_terms = []
                for v, coef in c["coeffs"].items():
                    if coef == 1:
                        constraint_terms.append(v)
                    elif coef == -1:
                        constraint_terms.append(f"-{v}")
                    else:
                        constraint_terms.append(f"{coef}*{v}")
                constraint_str = " + ".join(constraint_terms).replace("+ -", "- ")
                f.write(f"  ({chr(97+i)})  {constraint_str} {c['sense']} {c['rhs']}\n")
            f.write("\nBounds:\n")
            f.write("  " + ", ".join(f"{v} >= 0" for v in result['vars_list']) + "\n")
            f.write("\nVariable Definitions:\n")
            for letter, user_name in var_mapping.items():
                f.write(f"  {letter} = {user_name}\n")
        print(f"Formulation saved to {filename}")
    except Exception as e:
        print(f"Error saving file: {e}")

def run_example():
    """Run a sample LP problem"""
    print("\n" + "=" * 70)
    print("EXAMPLE: Product Mix Problem")
    print("=" * 70)
    print("A company produces two products with the following constraints:")
    print("  • 2 units of material + 1 unit of labor for product 'corn'")
    print("  • 1 unit of material + 1 unit of labor for product 'wheat'")
    print("  • Available: 100 units material, 80 units labor")
    print("  • Market limit: 40 units of corn")
    print("  • Profit: $3 per unit of corn, $2 per unit of wheat")
    print("=" * 70)
    
    # Variable mapping
    var_mapping = {'a': 'corn', 'b': 'wheat'}
    
    # Maximize profit from two products
    objective = {'a': 3, 'b': 2}  # profit coefficients
    constraints = [
        {'coeffs': {'a': 2, 'b': 1}, 'sense': '<=', 'rhs': 100},  # material constraint
        {'coeffs': {'a': 1, 'b': 1}, 'sense': '<=', 'rhs': 80},   # labor constraint
        {'coeffs': {'a': 1}, 'sense': '<=', 'rhs': 40},           # market constraint
    ]
    
    result = solve_lp(objective, constraints, maximize=True)
    print_formulation(result, var_mapping)
    print_solution(result, var_mapping)
    
    # Ask if user wants to save
    save = input("\nSave this example formulation to file? (y/n): ").lower().strip()
    if save == 'y':
        filename = input("Enter filename (default: lp_example.txt): ").strip()
        if not filename:
            filename = "lp_example.txt"
        save_formulation(result, filename, var_mapping)

# -------------------------
# Interactive User Interface
# -------------------------
def run_interactive():
    print("\n" + "=" * 70)
    print("                WELCOME TO THE LINEAR PROGRAMMING SOLVER!")
    print("=" * 70)
    print("\nYou will be asked to define variables, objective, and constraints.")
    print("This program will then solve your LP and display the formulation + solution.\n")

    while True:
        print("\n" + "-" * 50)
        print("MAIN MENU")
        print("-" * 50)
        print("1. Solve a new LP problem")
        print("2. Run example problem")
        print("3. Exit")
        print("-" * 50)
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            solve_new_problem()
        elif choice == '2':
            run_example()
        elif choice == '3':
            print("\n" + "=" * 70)
            print("Thank you for using the Linear Programming Solver!")
            print("=" * 70)
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def solve_new_problem():
    """Solve a user-defined LP problem"""
    print("\n" + "-" * 50)
    print("SOLVING NEW LP PROBLEM")
    print("-" * 50)
    
    # Variables
    num_vars = get_int_input("How many decision variables do you want? ")
    
    if num_vars <= 0:
        print("Number of variables must be positive.")
        return
        
    # Get user-defined variable names
    user_variables = []
    for i in range(num_vars):
        var_name = input(f"Enter name for variable #{i+1} (e.g., 'corn', 'wheat', 'labor'): ").strip()
        user_variables.append(var_name)
    
    # Generate internal letter variables
    internal_variables = generate_variable_names(num_vars)
    
    # Create mapping between internal letters and user names
    var_mapping = {}
    for i in range(num_vars):
        var_mapping[internal_variables[i]] = user_variables[i]
    
    print(f"\nVariable assignments:")
    for letter, user_name in var_mapping.items():
        print(f"   {letter} = {user_name}")

    # Objective
    while True:
        sense = input("\nDo you want to maximize or minimize the objective? (max/min): ").strip().lower()
        if sense in ['max', 'min']:
            maximize = (sense == "max")
            break
        print("Please enter 'max' or 'min'")

    objective = {}
    print(f"\nEnter coefficients for the objective function Z = ...")
    for internal_var, user_name in var_mapping.items():
        coef = get_float_input(f"Coefficient for {internal_var} ({user_name}): ")
        objective[internal_var] = coef

    # Constraints
    constraints = []
    num_constraints = get_int_input("\nHow many constraints? ")
    
    if num_constraints < 0:
        print("Number of constraints cannot be negative.")
        return
        
    for i in range(num_constraints):
        print(f"\nConstraint #{i+1} (will be labeled '{chr(97+i)}'):")
        coeffs = {}
        for internal_var, user_name in var_mapping.items():
            coef = get_float_input(f"Coefficient for {internal_var} ({user_name}) in this constraint (0 if not present): ", default=0)
            if abs(coef) > 1e-10:  # Avoid floating point precision issues
                coeffs[internal_var] = coef
        
        while True:
            sense = input("Enter inequality (<=, >=, =): ").strip()
            try:
                validate_constraint_sense(sense)
                break
            except ValueError as e:
                print(f"{e}")
                
        rhs = get_float_input("Right-hand side value: ")
        constraints.append({"coeffs": coeffs, "sense": sense, "rhs": rhs})

    # Solve
    print("\n" + "-" * 30)
    print("Solving your linear program...")
    print("-" * 30)
    result = solve_lp(objective, constraints, maximize=maximize)

    # Output
    print()
    print_formulation(result, var_mapping)
    print_solution(result, var_mapping)
    
    # Ask if user wants to save
    save = input("\nSave this formulation to file? (y/n): ").lower().strip()
    if save == 'y':
        filename = input("Enter filename (default: lp_formulation.txt): ").strip()
        if not filename:
            filename = "lp_formulation.txt"
        save_formulation(result, filename, var_mapping)

# -------------------------
# Main execution
# -------------------------
if __name__ == "__main__":
    run_interactive()

















