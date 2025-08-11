"""
Boolean Function Simplifier using Quine-McCluskey Algorithm
========================================================

This program implements the Quine-McCluskey algorithm for boolean function
simplification with a hybrid CLI input and GUI output approach.

Features:
- CLI input for number of variables and minterms
- Beautiful GUI display with truth table, K-map, and results
- Scrollable tables for large boolean functions
- Modern dark theme with green accents
- Automatic window sizing based on content

Author: [Your Name]
License: MIT
Version: 1.0.0
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
from itertools import product


class BooleanFunctionGUI:
    """
    Main GUI class for displaying boolean function simplification results.
    
    This class handles the creation and management of the GUI window,
    including the truth table, K-map, and results display.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI with the given root window.
        
        Args:
            root: The main Tkinter root window
        """
        self.root = root
        self.root.title("🔬 Boolean Function Simplifier")
        self.root.configure(bg='#1e1e1e')
        self.root.resizable(True, True)
        
        # Color scheme for the GUI
        self.colors = {
            'bg_dark': '#1e1e1e',      # Main background
            'bg_medium': '#2d2d2d',     # Secondary background
            'bg_light': '#f5f5dc',      # Table background (beige)
            'accent': '#4CAF50',        # Primary accent (green)
            'accent_dark': '#388E3C',   # Darker green
            'text_light': '#ffffff',    # Light text
            'text_dark': '#1e1e1e',    # Dark text
            'minterm_bg': '#4CAF50',   # Minterm cell background
            'zero_bg': '#e8f5e8',      # Zero cell background
            'border': '#000000'         # Black borders
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the main user interface components."""
        # Main title section
        self._create_title_section()
        
        # Tabbed interface for different views
        self._create_tabbed_interface()
        
        # Status bar at the bottom
        self._create_status_bar()
    
    def _create_title_section(self):
        """Create the title and subtitle labels."""
        title_frame = tk.Frame(self.root, bg=self.colors['bg_dark'])
        title_frame.pack(pady=10, fill='x')
        
        # Main title
        title_label = tk.Label(
            title_frame, 
            text="Boolean Function Simplifier", 
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['text_light'],
            bg=self.colors['bg_dark']
        )
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(
            title_frame, 
            text="Quine-McCluskey Algorithm", 
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['bg_dark']
        )
        subtitle_label.pack()
    
    def _create_tabbed_interface(self):
        """Create the notebook with tabs for different views."""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(pady=10, padx=10, fill='both', expand=True)
        
        # Truth Table tab
        self._create_truth_table_tab()
        
        # K-Map tab
        self._create_kmap_tab()
        
        # Results tab
        self._create_results_tab()
    
    def _create_truth_table_tab(self):
        """Create the truth table tab with scrollable canvas."""
        self.truth_table_frame = tk.Frame(
            self.notebook, 
            bg=self.colors['bg_medium']
        )
        self.notebook.add(self.truth_table_frame, text="📊 Truth Table")
        
        # Create scrollable canvas for truth table
        self.truth_table_canvas = tk.Canvas(
            self.truth_table_frame, 
            bg=self.colors['bg_light'],
            highlightthickness=0,
            width=800,
            height=600
        )
        
        # Create scrollbars
        self.truth_table_scrollbar_v = tk.Scrollbar(
            self.truth_table_frame, 
            orient="vertical", 
            command=self.truth_table_canvas.yview
        )
        self.truth_table_scrollbar_h = tk.Scrollbar(
            self.truth_table_frame, 
            orient="horizontal", 
            command=self.truth_table_canvas.xview
        )
        
        # Configure canvas scrolling
        self.truth_table_canvas.configure(
            yscrollcommand=self.truth_table_scrollbar_v.set,
            xscrollcommand=self.truth_table_scrollbar_h.set
        )
        
        # Pack scrollbars and canvas
        self.truth_table_scrollbar_v.pack(side="right", fill="y")
        self.truth_table_scrollbar_h.pack(side="bottom", fill="x")
        self.truth_table_canvas.pack(side="left", fill="both", expand=True)
    
    def _create_kmap_tab(self):
        """Create the K-map tab with scrollable canvas."""
        self.kmap_frame = tk.Frame(
            self.notebook, 
            bg=self.colors['bg_medium']
        )
        self.notebook.add(self.kmap_frame, text="🗺️ K-Map")
        
        # Create scrollable canvas for K-map
        self.kmap_canvas = tk.Canvas(
            self.kmap_frame, 
            bg=self.colors['bg_light'],
            highlightthickness=0,
            width=800,
            height=600
        )
        
        # Create scrollbars
        self.kmap_scrollbar_v = tk.Scrollbar(
            self.kmap_frame, 
            orient="vertical", 
            command=self.kmap_canvas.yview
        )
        self.kmap_scrollbar_h = tk.Scrollbar(
            self.kmap_frame, 
            orient="horizontal", 
            command=self.kmap_canvas.xview
        )
        
        # Configure canvas scrolling
        self.kmap_canvas.configure(
            yscrollcommand=self.kmap_scrollbar_v.set,
            xscrollcommand=self.kmap_scrollbar_h.set
        )
        
        # Pack scrollbars and canvas
        self.kmap_scrollbar_v.pack(side="right", fill="y")
        self.kmap_scrollbar_h.pack(side="bottom", fill="x")
        self.kmap_canvas.pack(side="left", fill="both", expand=True)
    
    def _create_results_tab(self):
        """Create the results tab with scrollable text."""
        self.results_frame = tk.Frame(
            self.notebook, 
            bg=self.colors['bg_medium']
        )
        self.notebook.add(self.results_frame, text="🎯 Results")
        
        # Create scrollable text widget for results
        self.results_text = scrolledtext.ScrolledText(
            self.results_frame, 
            height=15, 
            font=('Consolas', 10),
            bg=self.colors['bg_light'],
            fg=self.colors['text_dark'],
            relief='flat',
            borderwidth=0
        )
        self.results_text.pack(fill='both', expand=True, padx=10, pady=10)
    
    def _create_status_bar(self):
        """Create the status bar at the bottom of the window."""
        self.status_var = tk.StringVar()
        self.status_var.set("🚀 Ready to display results")
        
        status_bar = tk.Label(
            self.root, 
            textvariable=self.status_var, 
            relief='flat',
            anchor='w',
            bg=self.colors['accent'],
            fg=self.colors['text_light'],
            font=('Segoe UI', 9, 'bold')
        )
        status_bar.pack(side='bottom', fill='x', padx=0, pady=0)
    
    def draw_truth_table(self, n, minterms):
        """
        Draw a beautiful truth table with custom styling.
        
        Args:
            n: Number of variables
            minterms: List of minterm indices
        """
        self.truth_table_canvas.delete("all")
        
        # Table dimensions
        cell_width = 80
        cell_height = 35
        header_height = 45
        
        # Calculate total dimensions
        total_width = (n + 2) * cell_width
        total_height = (2**n + 1) * cell_height + header_height
        
        # Set canvas scroll region to match content size
        self.truth_table_canvas.configure(
            scrollregion=(0, 0, total_width, total_height)
        )
        
        # Draw header row
        self._draw_truth_table_header(n, cell_width, header_height)
        
        # Draw data rows
        self._draw_truth_table_rows(n, minterms, cell_width, cell_height, header_height)
        
        # Adjust window size to fit content
        self._resize_window_to_content(total_width, total_height)
        
        # Force update to ensure scrolling works
        self.truth_table_canvas.update_idletasks()
    
    def _draw_truth_table_header(self, n, cell_width, header_height):
        """Draw the header row of the truth table."""
        headers = [f"{chr(65+i)}" for i in range(n)] + ["Out", "Minterm"]
        
        for i, header in enumerate(headers):
            x = i * cell_width
            # Header cell background
            self.truth_table_canvas.create_rectangle(
                x, 0, x + cell_width, header_height,
                fill=self.colors['accent'], 
                outline=self.colors['border'], 
                width=2
            )
            # Header text
            self.truth_table_canvas.create_text(
                x + cell_width//2, header_height//2,
                text=header, 
                fill=self.colors['text_light'],
                font=('Segoe UI', 11, 'bold')
            )
    
    def _draw_truth_table_rows(self, n, minterms, cell_width, cell_height, header_height):
        """Draw the data rows of the truth table."""
        for row_idx, vals in enumerate(product([0, 1], repeat=n)):
            y = header_height + row_idx * cell_height
            idx = int("".join(map(str, vals)), 2)
            is_minterm = idx in minterms
            
            # Row background color
            row_bg = self.colors['minterm_bg'] if is_minterm else self.colors['zero_bg']
            
            # Draw variable columns
            for col_idx, val in enumerate(vals):
                x = col_idx * cell_width
                self._draw_table_cell(
                    x, y, cell_width, cell_height, 
                    str(val), row_bg, 'Consolas', 12, 'bold'
                )
            
            # Draw output column
            x = n * cell_width
            output_val = "1" if is_minterm else "0"
            self._draw_table_cell(
                x, y, cell_width, cell_height, 
                output_val, row_bg, 'Consolas', 12, 'bold'
            )
            
            # Draw minterm column
            x = (n + 1) * cell_width
            minterm_str = f"m{idx}" if is_minterm else ""
            self._draw_table_cell(
                x, y, cell_width, cell_height, 
                minterm_str, row_bg, 'Consolas', 10
            )
    
    def _draw_table_cell(self, x, y, width, height, text, bg_color, font_family, font_size, font_weight=''):
        """Draw a single table cell with the given properties."""
        # Cell background
        self.truth_table_canvas.create_rectangle(
            x, y, x + width, y + height,
            fill=bg_color, 
            outline=self.colors['border'], 
            width=1
        )
        # Cell text
        self.truth_table_canvas.create_text(
            x + width//2, y + height//2,
            text=text, 
            fill=self.colors['text_dark'],
            font=(font_family, font_size, font_weight)
        )
    
    def _resize_window_to_content(self, content_width, content_height):
        """Resize the window to fit the content with minimal padding."""
        # Add padding for window borders and scrollbars
        window_width = content_width + 60
        window_height = content_height + 120
        
        # Set window size
        self.root.geometry(f"{window_width}x{window_height}")
        
        # Center the window on screen
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    def draw_kmap(self, n, minterms):
        """
        Draw a sleek K-map like a tic-tac-toe table.
        
        Args:
            n: Number of variables
            minterms: List of minterm indices
        """
        self.kmap_canvas.delete("all")
        
        # Determine K-map dimensions
        if n <= 2:
            row_vars = 1
        elif n <= 4:
            row_vars = n // 2
        else:
            row_vars = n // 2
        col_vars = n - row_vars

        # Generate Gray code labels
        row_labels = generate_gray_code(row_vars)
        col_labels = generate_gray_code(col_vars)

        # K-map dimensions
        cell_size = 60
        label_width = 80
        label_height = 40
        
        # Calculate total dimensions
        total_width = len(col_labels) * cell_size + label_width
        total_height = len(row_labels) * cell_size + label_height
        
        # Set canvas scroll region
        self.kmap_canvas.configure(
            scrollregion=(0, 0, total_width, total_height)
        )
        
        # Draw K-map components
        self._draw_kmap_labels(row_labels, col_labels, cell_size, label_width, label_height)
        self._draw_kmap_cells(row_labels, col_labels, minterms, cell_size, label_width, label_height)
        
        # Force update to ensure scrolling works
        self.kmap_canvas.update_idletasks()
    
    def _draw_kmap_labels(self, row_labels, col_labels, cell_size, label_width, label_height):
        """Draw the row and column labels for the K-map."""
        # Draw column labels
        for i, col_label in enumerate(col_labels):
            x = label_width + i * cell_size
            self.kmap_canvas.create_text(
                x + cell_size//2, label_height//2,
                text=col_label, 
                fill=self.colors['text_dark'],
                font=('Consolas', 11, 'bold')
            )
        
        # Draw row labels
        for i, row_label in enumerate(row_labels):
            y = label_height + i * cell_size
            self.kmap_canvas.create_text(
                label_width//2, y + cell_size//2,
                text=row_label, 
                fill=self.colors['text_dark'],
                font=('Consolas', 11, 'bold')
            )
    
    def _draw_kmap_cells(self, row_labels, col_labels, minterms, cell_size, label_width, label_height):
        """Draw the K-map cells with values."""
        for i, row_label in enumerate(row_labels):
            for j, col_label in enumerate(col_labels):
                x = label_width + j * cell_size
                y = label_height + i * cell_size
                
                # Calculate minterm index
                bits = row_label + col_label
                idx = int(bits, 2)
                is_minterm = idx in minterms
                
                # Cell background color
                cell_bg = self.colors['minterm_bg'] if is_minterm else self.colors['zero_bg']
                
                # Draw cell
                self.kmap_canvas.create_rectangle(
                    x, y, x + cell_size, y + cell_size,
                    fill=cell_bg, 
                    outline=self.colors['border'], 
                    width=2
                )
                
                # Cell value
                value = "1" if is_minterm else "0"
                self.kmap_canvas.create_text(
                    x + cell_size//2, y + cell_size//2,
                    text=value, 
                    fill=self.colors['text_dark'],
                    font=('Consolas', 16, 'bold')
                )
    
    def display_results(self, results_output):
        """
        Display the results in the GUI.
        
        Args:
            results_output: Formatted string containing the results
        """
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, results_output)
        self.status_var.set("✅ Results displayed successfully")
        self.notebook.select(2)


# =============================================================================
# CORE ALGORITHM FUNCTIONS
# =============================================================================

def generate_gray_code(n):
    """
    Generate Gray code sequence of length n.
    
    Args:
        n: Length of the Gray code sequence
        
    Returns:
        List of Gray code strings
    """
    if n == 0:
        return ["0"]
    if n == 1:
        return ["0", "1"]
    
    prev = generate_gray_code(n - 1)
    return ["0" + code for code in prev] + ["1" + code for code in reversed(prev)]


def group_by_ones(minterms, n):
    """
    Group minterms by the number of 1s in their binary representation.
    
    Args:
        minterms: List of minterm indices
        n: Number of variables
        
    Returns:
        Dictionary with number of 1s as keys and sets of binary strings as values
    """
    groups = {}
    for m in minterms:
        bin_m = format(m, f"0{n}b")
        ones = bin_m.count("1")
        groups.setdefault(ones, set()).add(bin_m)
    return groups


def combine_terms(groups):
    """
    Combine terms that differ by exactly one bit.
    
    Args:
        groups: Dictionary of minterm groups
        
    Returns:
        Tuple of (new_groups, prime_implicants)
    """
    new_groups = {}
    marked = set()
    all_terms = set()
    
    keys = sorted(groups.keys())
    for i in range(len(keys) - 1):
        g1 = groups[keys[i]]
        g2 = groups[keys[i + 1]]
        
        for term1 in g1:
            for term2 in g2:
                # Count differences between terms
                diff_count = sum(a != b for a, b in zip(term1, term2))
                if diff_count == 1:
                    marked.add(term1)
                    marked.add(term2)
                    # Combine terms, replacing different bit with '-'
                    combined = "".join(a if a == b else "-" for a, b in zip(term1, term2))
                    new_groups.setdefault(keys[i], set()).add(combined)
    
    # Add unmarked terms as prime implicants
    for g in groups.values():
        for term in g:
            if term not in marked:
                all_terms.add(term)
    
    return new_groups, all_terms


def get_prime_implicants(minterms, n):
    """
    Find all prime implicants using the Quine-McCluskey algorithm.
    
    Args:
        minterms: List of minterm indices
        n: Number of variables
        
    Returns:
        Set of prime implicants
    """
    groups = group_by_ones(minterms, n)
    prime_implicants = set()
    
    while groups:
        new_groups, new_primes = combine_terms(groups)
        prime_implicants.update(new_primes)
        
        if not new_groups:
            break
        groups = new_groups
    
    return prime_implicants


def covers(implicant, minterm):
    """
    Check if a prime implicant covers a specific minterm.
    
    Args:
        implicant: Prime implicant string (may contain '-')
        minterm: Minterm index
        
    Returns:
        True if the implicant covers the minterm, False otherwise
    """
    minterm_bin = format(minterm, f"0{len(implicant)}b")
    for a, b in zip(implicant, minterm_bin):
        if a != "-" and a != b:
            return False
    return True


def find_essential_prime_implicants(prime_implicants, minterms):
    """
    Find essential prime implicants.
    
    An essential prime implicant is one that uniquely covers
    at least one minterm.
    
    Args:
        prime_implicants: Set of all prime implicants
        minterms: List of minterm indices
        
    Returns:
        Set of essential prime implicants
    """
    essential = set()
    for m in minterms:
        covering_implicants = []
        for pi in prime_implicants:
            if covers(pi, m):
                covering_implicants.append(pi)
        
        # If only one implicant covers this minterm, it's essential
        if len(covering_implicants) == 1:
            essential.add(covering_implicants[0])
    
    return essential


def find_minimal_cover(prime_implicants, minterms):
    """
    Find the minimal cover using a greedy approach.
    
    Args:
        prime_implicants: Set of all prime implicants
        minterms: List of minterm indices
        
    Returns:
        Set of prime implicants that form the minimal cover
    """
    essential = find_essential_prime_implicants(prime_implicants, minterms)
    remaining_minterms = set(minterms)
    
    # Remove minterms covered by essential prime implicants
    for epi in essential:
        for m in list(remaining_minterms):
            if covers(epi, m):
                remaining_minterms.remove(m)
    
    # If all minterms are covered by essential PIs, we're done
    if not remaining_minterms:
        return essential
    
    # Use greedy approach for remaining minterms
    remaining_pis = prime_implicants - essential
    selected_pis = set(essential)
    
    while remaining_minterms:
        best_pi = None
        best_coverage = 0
        
        # Find PI that covers the most remaining minterms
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


# =============================================================================
# BOOLEAN FUNCTION GENERATION
# =============================================================================

def generate_standard_boolean_function(minterms, n):
    """
    Generate the standard sum-of-products (SOP) boolean function.
    
    Args:
        minterms: List of minterm indices
        n: Number of variables
        
    Returns:
        String representation of the standard boolean function
    """
    terms = []
    for m in minterms:
        bin_m = format(m, f"0{n}b")
        term_parts = []
        for i, bit in enumerate(bin_m):
            if bit == '1':
                term_parts.append(f"{chr(65+i)}")
            else:
                term_parts.append(f"{chr(65+i)}'")
        terms.append("(" + "·".join(term_parts) + ")")
    
    return " + ".join(terms)


def implicant_to_expression(implicant, n):
    """
    Convert a prime implicant to a boolean expression.
    
    Args:
        implicant: Prime implicant string (may contain '-')
        n: Number of variables
        
    Returns:
        String representation of the boolean expression
    """
    parts = []
    for i, bit in enumerate(implicant):
        if bit == '1':
            parts.append(f"{chr(65+i)}")
        elif bit == '0':
            parts.append(f"{chr(65+i)}'")
        # Skip '-' (don't care) bits
    
    return "·".join(parts) if parts else "1"


def generate_simplified_boolean_function(prime_implicants, n):
    """
    Generate the simplified boolean function from prime implicants.
    
    Args:
        prime_implicants: Set of prime implicants
        n: Number of variables
        
    Returns:
        String representation of the simplified boolean function
    """
    if not prime_implicants:
        return "0"
    
    terms = []
    for pi in prime_implicants:
        expr = implicant_to_expression(pi, n)
        if expr != "1":
            terms.append(expr)
    
    return " + ".join(terms) if terms else "1"


def generate_results_output(n, minterms):
    """
    Generate formatted output for all results.
    
    Args:
        n: Number of variables
        minterms: List of minterm indices
        
    Returns:
        Formatted string containing all results
    """
    output = []
    output.append(f"Results for {n} variables with minterms {minterms}")
    output.append("=" * 60)
    output.append("")
    
    # Standard boolean function
    standard_function = generate_standard_boolean_function(minterms, n)
    output.append("Standard Boolean Function (SOP):")
    output.append(f"F = {standard_function}")
    output.append("")
    
    # Find prime implicants and minimal cover
    prime_implicants = get_prime_implicants(minterms, n)
    essential = find_essential_prime_implicants(prime_implicants, minterms)
    minimal_cover = find_minimal_cover(prime_implicants, minterms)
    
    # Prime implicants
    output.append(f"Prime Implicants ({len(prime_implicants)}):")
    for pi in sorted(prime_implicants):
        expr = implicant_to_expression(pi, n)
        output.append(f"  {pi} → {expr}")
    
    output.append("")
    output.append(f"Essential Prime Implicants ({len(essential)}):")
    for epi in sorted(essential):
        expr = implicant_to_expression(epi, n)
        output.append(f"  {epi} → {expr}")
    
    output.append("")
    output.append(f"Minimal Cover ({len(minimal_cover)}):")
    for pi in sorted(minimal_cover):
        expr = implicant_to_expression(pi, n)
        output.append(f"  {pi} → {expr}")
    
    output.append("")
    output.append("Simplified Boolean Function:")
    simplified_function = generate_simplified_boolean_function(minimal_cover, n)
    output.append(f"F = {simplified_function}")
    
    return "\n".join(output)


# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """Main program entry point."""
    try:
        print("Boolean Function Simplifier using Quine-McCluskey Algorithm")
        print("=" * 60)
        print("This version will display results in a beautiful GUI window!")
        print("=" * 60)
        
        # Get user input
        n = int(input("Enter number of variables: "))
        minterm_input = input("Enter minterms (comma-separated): ")
        minterms = sorted(set(int(x) for x in minterm_input.split(",") if x.strip().isdigit()))

        if not minterms:
            print("No valid minterms provided!")
            return

        print(f"\nNumber of variables: {n}")
        print(f"Minterms: {minterms}")
        print("\nGenerating beautiful GUI display...")
        
        # Generate results
        results_output = generate_results_output(n, minterms)
        
        # Create and display GUI
        root = tk.Tk()
        app = BooleanFunctionGUI(root)
        
        app.draw_truth_table(n, minterms)
        app.draw_kmap(n, minterms)
        app.display_results(results_output)
        
        root.mainloop()
            
    except ValueError as e:
        print(f"Error: Invalid input - {e}")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
