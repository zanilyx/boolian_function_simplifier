from itertools import product

# -----------------------------
# Gray code generation
# -----------------------------
def gray_code(n):
    if n == 0:
        return ["0"]
    if n == 1:
        return ["0", "1"]
    prev = gray_code(n - 1)
    return ["0" + code for code in prev] + ["1" + code for code in reversed(prev)]

# -----------------------------
# Group minterms by 1-count
# -----------------------------
def group_by_ones(minterms, n):
    groups = {}
    for m in minterms:
        bin_m = format(m, f"0{n}b")
        ones = bin_m.count("1")
        groups.setdefault(ones, set()).add(bin_m)
    return groups

# -----------------------------
# Combine terms differing by 1 bit
# -----------------------------
def combine_terms(groups):
    new_groups = {}
    marked = set()
    all_terms = set()
    
    keys = sorted(groups.keys())
    for i in range(len(keys) - 1):
        g1 = groups[keys[i]]
        g2 = groups[keys[i + 1]]
        for term1 in g1:
            for term2 in g2:
                diff_count = sum(a != b for a, b in zip(term1, term2))
                if diff_count == 1:
                    marked.add(term1)
                    marked.add(term2)
                    combined = "".join(a if a == b else "-" for a, b in zip(term1, term2))
                    new_groups.setdefault(keys[i], set()).add(combined)
    
    # Keep unmarked terms (prime implicants)
    for g in groups.values():
        for term in g:
            if term not in marked:
                all_terms.add(term)
    
    return new_groups, all_terms

# -----------------------------
# Quine–McCluskey to find prime implicants
# -----------------------------
def get_prime_implicants(minterms, n):
    groups = group_by_ones(minterms, n)
    prime_implicants = set()
    
    while groups:
        new_groups, new_primes = combine_terms(groups)
        prime_implicants.update(new_primes)
        
        # If no new combinations found, break
        if not new_groups:
            break
        groups = new_groups
    
    return prime_implicants

# -----------------------------
# Check if implicant covers a minterm
# -----------------------------
def covers(implicant, minterm):
    minterm_bin = format(minterm, f"0{len(implicant)}b")
    for a, b in zip(implicant, minterm_bin):
        if a != "-" and a != b:
            return False
    return True

# -----------------------------
# Find essential prime implicants
# -----------------------------
def find_essential_prime_implicants(prime_implicants, minterms):
    essential = set()
    for m in minterms:
        covering_implicants = []
        for pi in prime_implicants:
            if covers(pi, m):
                covering_implicants.append(pi)
        if len(covering_implicants) == 1:
            essential.add(covering_implicants[0])
    return essential

# -----------------------------
# Find minimal cover using Petrick's method
# -----------------------------
def find_minimal_cover(prime_implicants, minterms):
    # Create coverage matrix
    coverage_matrix = {}
    for m in minterms:
        coverage_matrix[m] = []
        for pi in prime_implicants:
            if covers(pi, m):
                coverage_matrix[m].append(pi)
    
    # Find essential prime implicants
    essential = find_essential_prime_implicants(prime_implicants, minterms)
    
    # Remove covered minterms
    remaining_minterms = set(minterms)
    for epi in essential:
        for m in list(remaining_minterms):
            if covers(epi, m):
                remaining_minterms.remove(m)
    
    # If all minterms are covered by essential PIs, return them
    if not remaining_minterms:
        return essential
    
    # For remaining minterms, find minimal cover
    # This is a simplified approach - in practice, you might want to implement
    # the full Petrick's method for optimal results
    remaining_pis = prime_implicants - essential
    
    # Simple greedy approach: add PIs that cover the most remaining minterms
    selected_pis = set(essential)
    while remaining_minterms:
        best_pi = None
        best_coverage = 0
        
        for pi in remaining_pis:
            coverage = sum(1 for m in remaining_minterms if covers(pi, m))
            if coverage > best_coverage:
                best_coverage = coverage
                best_pi = pi
        
        if best_pi:
            selected_pis.add(best_pi)
            # Remove covered minterms
            for m in list(remaining_minterms):
                if covers(best_pi, m):
                    remaining_minterms.remove(m)
        else:
            break
    
    return selected_pis

# -----------------------------
# Generate standard boolean function (SOP form)
# -----------------------------
def generate_standard_boolean_function(minterms, n):
    terms = []
    for m in minterms:
        bin_m = format(m, f"0{n}b")
        term_parts = []
        for i, bit in enumerate(bin_m):
            if bit == '1':
                term_parts.append(f"{chr(65+i)}")  # A, B, C, D, etc.
            else:
                term_parts.append(f"{chr(65+i)}'")  # A', B', C', D', etc.
        terms.append("(" + "·".join(term_parts) + ")")
    
    return " + ".join(terms)

# -----------------------------
# Convert implicant to boolean expression
# -----------------------------
def implicant_to_expression(implicant, n):
    parts = []
    for i, bit in enumerate(implicant):
        if bit == '1':
            parts.append(f"{chr(65+i)}")  # A, B, C, D, etc.
        elif bit == '0':
            parts.append(f"{chr(65+i)}'")  # A', B', C', D', etc.
        # bit == '-' means don't care, so skip it
    
    if not parts:
        return "1"  # All don't cares
    return "·".join(parts)

# -----------------------------
# Generate simplified boolean function
# -----------------------------
def generate_simplified_boolean_function(prime_implicants, n):
    if not prime_implicants:
        return "0"
    
    terms = []
    for pi in prime_implicants:
        expr = implicant_to_expression(pi, n)
        if expr != "1":  # Don't add redundant 1 terms
            terms.append(expr)
    
    if not terms:
        return "1"
    
    return " + ".join(terms)

# -----------------------------
# Draw truth table
# -----------------------------
def draw_truth_table(n, minterms):
    print("\nTruth Table")
    print(" ".join([f"{chr(65+i)}" for i in range(n)]) + " | Out")
    print("-" * (3 * n + 6))
    for vals in product([0, 1], repeat=n):
        idx = int("".join(map(str, vals)), 2)
        print(" ".join(map(str, vals)) + "  |  " + ("1" if idx in minterms else "0"))

# -----------------------------
# Draw K-map
# -----------------------------
def draw_kmap(n, minterms):
    if n <= 2:
        row_vars = 1
    elif n <= 4:
        row_vars = n // 2
    else:
        row_vars = n // 2
    col_vars = n - row_vars

    row_labels = gray_code(row_vars)
    col_labels = gray_code(col_vars)

    print("\nK-map:")
    print(" " * (row_vars + 1), end="")
    for c in col_labels:
        print(c, end=" ")
    print()
    for r in row_labels:
        print(r, end=" ")
        for c in col_labels:
            bits = r + c
            idx = int(bits, 2)
            print("1" if idx in minterms else "0", end="  ")
        print()

# -----------------------------
# Test function to verify logic
# -----------------------------

# -----------------------------
# Main
# -----------------------------
def main():
    try:
        print("Boolean Function Simplifier using Quine-McCluskey Algorithm")
        print("=" * 60)
        

        if True:
            n = int(input("Enter number of variables: "))
            minterm_input = input("Enter minterms (comma-separated): ")
            minterms = sorted(set(int(x) for x in minterm_input.split(",") if x.strip().isdigit()))

            if not minterms:
                print("No valid minterms provided!")
                return

            print(f"\nNumber of variables: {n}")
            print(f"Minterms: {minterms}")
            
            draw_truth_table(n, minterms)
            draw_kmap(n, minterms)

            # Generate standard boolean function
            standard_function = generate_standard_boolean_function(minterms, n)
            print(f"\nStandard Boolean Function (SOP):")
            print(f"F = {standard_function}")

            # Find prime implicants and essential ones
            prime_implicants = get_prime_implicants(minterms, n)
            essential = find_essential_prime_implicants(prime_implicants, minterms)
            minimal_cover = find_minimal_cover(prime_implicants, minterms)

            print(f"\nPrime Implicants ({len(prime_implicants)}):")
            for pi in sorted(prime_implicants):
                print(f"  {pi} → {implicant_to_expression(pi, n)}")
            
            print(f"\nEssential Prime Implicants ({len(essential)}):")
            for epi in sorted(essential):
                print(f"  {epi} → {implicant_to_expression(epi, n)}")

            print(f"\nMinimal Cover ({len(minimal_cover)}):")
            for pi in sorted(minimal_cover):
                print(f"  {pi} → {implicant_to_expression(pi, n)}")

            # Generate simplified boolean function using minimal cover
            simplified_function = generate_simplified_boolean_function(minimal_cover, n)
            print(f"\nSimplified Boolean Function (Minimal Cover):")
            print(f"F = {simplified_function}")            
    except ValueError as e:
        print(f"Error: Invalid input - {e}")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
