# -*- coding: utf-8 -*-
"""
Created on Mon Apr 14 12:52:37 2025

@author: sgaut
"""



"""
PERT Critical Path Analyzer with Activity Numbers and Names

This program performs comprehensive project analysis using the Program Evaluation and Review Technique (PERT).
It calculates:
1. Expected time for each activity using: t = (a + 4m + b) / 6
2. All possible paths through the project network
3. The critical path (longest path) that determines project duration

Key Features:
- Handles both activity numbers and descriptive names
- Validates activity dependencies and time estimates
- Provides detailed output of all paths and their durations
- Identifies the critical path that determines project timeline

Input Requirements:
- Activities must be entered with: number, name, predecessors, a, m, b
- Time estimates must satisfy: a ≤ m ≤ b (all positive numbers)
- Predecessors must reference existing activity numbers

Where:
- a = Optimistic time (minimum possible duration)
- m = Most likely time (best estimate)
- b = Pessimistic time (maximum possible duration)
"""




def calculate_expected_time(a, m, b):
    """
    Calculate the expected time using the PERT formula.
    
    Args:
        a (float): Optimistic time estimate (minimum duration)
        m (float): Most likely time estimate (normal duration)
        b (float): Pessimistic time estimate (maximum duration)
        
    Returns:
        float: Expected time rounded to 2 decimal places
    """
    return round((a + 4 * m + b) / 6, 2)

def validate_input(a, m, b):
    """
    Validate time estimates meet PERT requirements.
    
    Args:
        a (float): Optimistic time estimate
        m (float): Most likely time estimate
        b (float): Pessimistic time estimate
        
    Raises:
        ValueError: If estimates violate PERT requirements
    """
    if not (a > 0 and m > 0 and b > 0):
        raise ValueError("All time estimates must be positive numbers")
    if not (a <= m <= b):
        raise ValueError("Time estimates must satisfy: optimistic ≤ most likely ≤ pessimistic")

def find_all_paths(graph, start, end, path=None):
    """
    Recursively find all paths from start to end node in the activity graph.
    
    Args:
        graph (dict): The project network represented as adjacency list
        start (str): Starting activity number
        end (str): Ending activity number
        path (list): Current path being explored (used in recursion)
        
    Returns:
        list: All possible paths from start to end
    """
    if path is None:
        path = []
    path = path + [start]
    
    if start == end:
        return [path]
    
    if start not in graph:
        return []
    
    paths = []
    for node in graph[start]:
        if node not in path:
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

def main():
    """
    Main program execution for PERT analysis.
    
    Handles:
    - User input collection and validation
    - Activity network construction
    - Path finding and duration calculation
    - Critical path identification
    - Results presentation
    """
    print("PERT Critical Path Analyzer\n")
    
    # Get unit of measurement
    unit = input("Enter time unit (e.g., days, weeks, months): ").strip().lower()
    if not unit:
        unit = "units of Time"  # default if user doesn't specify
    
    print("Enter activities in format: number,name,predecessors,a,m,b")
    print(f"(Time estimates should be in consistant {unit})")
    print("(For start activities, leave predecessors empty)")
    print("(For multiple predecessors, separate with spaces")
    print("(Activity names limited to 25 characters)")
    print("Example: 1,General Design,,2,3,4")
    print("Example: 3,Airframe Design,1,5,6,7")
    print("Example: 9,Assemble test aircraft,5 6 7,4,6,10")
    print("Type 'done' when finished.\n")

    MAX_NAME_LENGTH = 25  # Character limit for activity names


    # Data structures to store project information
    activities = {}      # Complete activity data by number
    activity_names = {}  # Mapping of numbers to names
    successors = {}      # Successor relationships for path finding
    times = {}           # Expected times for each activity

    # Activity input loop
    while True:
        line = input("Enter activity (or 'done'): ").strip()
        if line.lower() == 'done':
            break
        
        try:
            # Parse and validate input components
            parts = [p.strip() for p in line.split(',')]
            if len(parts) != 6:
                raise ValueError("Exactly 6 values required: number,name,predecessors,a,m,b")
            
            num, name, preds_str, a_str, m_str, b_str = parts
            
            # Validate name length
            if len(name) > MAX_NAME_LENGTH:
                raise ValueError(f"Activity name must be ≤ {MAX_NAME_LENGTH} chars")
            
            # Validate activity number uniqueness
            if num in activities:
                raise ValueError(f"Activity number {num} already exists")
            
            # Process and validate predecessors
            preds = [p.strip() for p in preds_str.split()] if preds_str else []
            for pred in preds:
                if pred not in activities:
                    raise ValueError(f"Predecessor {pred} doesn't exist")
            
            # Validate and process time estimates
            try:
                a, m, b = float(a_str), float(m_str), float(b_str)
                validate_input(a, m, b)
            except ValueError as e:
                raise ValueError(f"Invalid time estimates: {e}")
            
            # Calculate and store activity data
            t = calculate_expected_time(a, m, b)
            activities[num] = {'name': name, 'preds': preds, 'time': t}
            activity_names[num] = name
            times[num] = t
            
            # Build successor relationships for path finding
            for pred in preds:
                successors.setdefault(pred, []).append(num)
            
        except ValueError as e:
            print(f"Error: {e}. Please try again.")

    # Check if any activities were entered
    if not activities:
        print("\nNo activities were entered.")
        return

    # Display all activities in a formatted table
    print("\nActivity Details:")
    print("-" * 70)
    print(f"{'Num':<5} {'Name':<25} {'Predecessors':<15} {'Time':>10}")
    print("-" * 70)
    for num in sorted(activities.keys(), key=lambda x: int(x)):
        activity = activities[num]
        preds = ' '.join(activity['preds']) if activity['preds'] else 'None'
        print(f"{num:<5} {activity['name']:<25} {preds:<15} {activity['time']:>10.2f}")

    # Identify start and end nodes for path finding
    start_nodes = [num for num in activities if not activities[num]['preds']]
    end_nodes = [num for num in activities if num not in successors or not successors[num]]

    # Build the complete project network graph
    graph = {num: successors.get(num, []) for num in activities}
    
    # Find all possible paths through the project network
    all_paths = []
    for start in start_nodes:
        for end in end_nodes:
            paths = find_all_paths(graph, start, end)
            all_paths.extend(paths)

    if not all_paths:
        print("\nNo valid paths found in the network.")
        return

    # Calculate duration for each path and prepare display data
    path_data = []
    for i, path in enumerate(all_paths, 1):
        duration = sum(times[node] for node in path)
        path_names = [f"{node}({activity_names[node]})" for node in path]
        path_data.append((i, path_names, duration))

    # Display all paths with their durations
    print("\nPaths:")
    print("-" * 80)
    for i, path_names, duration in path_data:
        path_str = " → ".join(["Start"] + path_names + ["End"])
        print(f"Path {i}:")
        print(f"  Route: {path_str}")
        print(f"  Duration: {duration:.2f} {unit}\n")

    # Identify and display the critical path
    critical_path = max(path_data, key=lambda x: x[2])
    print("\nResults:")
    print("=" * 60)
    print(f"Critical Path: Path {critical_path[0]}")
    print(f"Total Duration: {critical_path[2]:.2f} {unit}")
    print("=" * 60)

if __name__ == "__main__":
    main()
    
    
    
    