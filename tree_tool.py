import math

def analyze_recurrence(n_values):
    output_str = f"{'n':<10} | {'Level':<6} | {'Subproblems':<12} | {'Size':<10} | {'Cost':<10}\n"
    output_str += "-" * 55 + "\n"

    for n in n_values:
        # The depth of the tree for T(n) = 3T(n/3) + n is log3(n)
        depth = int(math.log(n, 3))
        total_estimated_t = 0
        
        for i in range(depth + 1):
            num_subproblems = 3**i
            subproblem_size = n / (3**i)
            level_cost = num_subproblems * subproblem_size
            total_estimated_t += level_cost
            
            output_str += f"{n:<10} | {i:<6} | {num_subproblems:<12} | {subproblem_size:<10.2f} | {level_cost:<10.2f}\n"
        
        # Changed '≈' to '=' to avoid encoding errors on Windows
        output_str += f"Total estimated T({n}) = {total_estimated_t}\n"
        output_str += "-" * 55 + "\n"

    # Θ-notation result
    complexity = "Asymptotic Complexity: Θ(n log n)"
    output_str += f"\n{complexity}\n"
    
    print(output_str)
    
    # Explicitly set encoding to 'utf-8' to prevent 'charmap' errors
    with open("tree_results.txt", "w", encoding="utf-8") as f:
        f.write(output_str)

n_list = [3, 9, 27, 81, 243]
analyze_recurrence(n_list)