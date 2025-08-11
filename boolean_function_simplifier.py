import tkinter as tk
from tkinter import ttk, scrolledtext
from itertools import product


class BooleanFunctionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔬 Boolean Function Simplifier")
        self.root.configure(bg='#1e1e1e')
        self.root.resizable(True, True)
        
        self.colors = {
            'bg_dark': '#1e1e1e',
            'bg_medium': '#2d2d2d',
            'bg_light': '#f5f5dc',
            'accent': '#4CAF50',
            'text_light': '#ffffff',
            'text_dark': '#1e1e1e',
            'minterm_bg': '#4CAF50',
            'zero_bg': '#e8f5e8',
            'border': '#000000'
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        self._create_title_section()
        self._create_tabbed_interface()
        self._create_status_bar()
    
    def _create_title_section(self):
        title_frame = tk.Frame(self.root, bg=self.colors['bg_dark'])
        title_frame.pack(pady=10, fill='x')
        
        title_label = tk.Label(
            title_frame, 
            text="Boolean Function Simplifier", 
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['text_light'],
            bg=self.colors['bg_dark']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame, 
            text="Quine-McCluskey Algorithm", 
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['accent'],
            bg=self.colors['bg_dark']
        )
        subtitle_label.pack()
    
    def _create_tabbed_interface(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(pady=10, padx=10, fill='both', expand=True)
        
        self._create_truth_table_tab()
        self._create_kmap_tab()
        self._create_results_tab()
    
    def _create_truth_table_tab(self):
        self.truth_table_frame = tk.Frame(self.notebook, bg=self.colors['bg_medium'])
        self.notebook.add(self.truth_table_frame, text="📊 Truth Table")
        
        self.truth_table_canvas = tk.Canvas(
            self.truth_table_frame, 
            bg=self.colors['bg_light'],
            highlightthickness=0,
            width=800,
            height=600
        )
        
        self.truth_table_scrollbar_v = tk.Scrollbar(
            self.truth_table_frame, orient="vertical", command=self.truth_table_canvas.yview
        )
        self.truth_table_scrollbar_h = tk.Scrollbar(
            self.truth_table_frame, orient="horizontal", command=self.truth_table_canvas.xview
        )
        
        self.truth_table_canvas.configure(
            yscrollcommand=self.truth_table_scrollbar_v.set,
            xscrollcommand=self.truth_table_scrollbar_h.set
        )
        
        self.truth_table_scrollbar_v.pack(side="right", fill="y")
        self.truth_table_scrollbar_h.pack(side="bottom", fill="x")
        self.truth_table_canvas.pack(side="left", fill="both", expand=True)
    
    def _create_kmap_tab(self):
        self.kmap_frame = tk.Frame(self.notebook, bg=self.colors['bg_medium'])
        self.notebook.add(self.kmap_frame, text="🗺️ K-Map")
        
        self.kmap_canvas = tk.Canvas(
            self.kmap_frame, 
            bg=self.colors['bg_light'],
            highlightthickness=0,
            width=800,
            height=600
        )
        
        self.kmap_scrollbar_v = tk.Scrollbar(
            self.kmap_frame, orient="vertical", command=self.kmap_canvas.yview
        )
        self.kmap_scrollbar_h = tk.Scrollbar(
            self.kmap_frame, orient="horizontal", command=self.kmap_canvas.xview
        )
        
        self.kmap_canvas.configure(
            yscrollcommand=self.kmap_scrollbar_v.set,
            xscrollcommand=self.kmap_scrollbar_h.set
        )
        
        self.kmap_scrollbar_v.pack(side="right", fill="y")
        self.kmap_scrollbar_h.pack(side="bottom", fill="x")
        self.kmap_canvas.pack(side="left", fill="both", expand=True)
    
    def _create_results_tab(self):
        self.results_frame = tk.Frame(self.notebook, bg=self.colors['bg_medium'])
        self.notebook.add(self.results_frame, text="🎯 Results")
        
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
        self.truth_table_canvas.delete("all")
        
        cell_width = 80
        cell_height = 35
        header_height = 45
        
        total_width = (n + 2) * cell_width
        total_height = (2**n + 1) * cell_height + header_height
        
        self.truth_table_canvas.configure(scrollregion=(0, 0, total_width, total_height))
        
        self._draw_truth_table_header(n, cell_width, header_height)
        self._draw_truth_table_rows(n, minterms, cell_width, cell_height, header_height)
        
        self._resize_window_to_content(total_width, total_height)
        self.truth_table_canvas.update_idletasks()
    
    def _draw_truth_table_header(self, n, cell_width, header_height):
        headers = [f"{chr(65+i)}" for i in range(n)] + ["Out", "Minterm"]
        
        for i, header in enumerate(headers):
            x = i * cell_width
            self.truth_table_canvas.create_rectangle(
                x, 0, x + cell_width, header_height,
                fill=self.colors['accent'], 
                outline=self.colors['border'], 
                width=2
            )
            self.truth_table_canvas.create_text(
                x + cell_width//2, header_height//2,
                text=header, 
                fill=self.colors['text_light'],
                font=('Segoe UI', 11, 'bold')
            )
    
    def _draw_truth_table_rows(self, n, minterms, cell_width, cell_height, header_height):
        for row_idx, vals in enumerate(product([0, 1], repeat=n)):
            y = header_height + row_idx * cell_height
            idx = int("".join(map(str, vals)), 2)
            is_minterm = idx in minterms
            
            row_bg = self.colors['minterm_bg'] if is_minterm else self.colors['zero_bg']
            
            for col_idx, val in enumerate(vals):
                x = col_idx * cell_width
                self._draw_table_cell(x, y, cell_width, cell_height, str(val), row_bg, 'Consolas', 12, 'bold')
            
            x = n * cell_width
            output_val = "1" if is_minterm else "0"
            self._draw_table_cell(x, y, cell_width, cell_height, output_val, row_bg, 'Consolas', 12, 'bold')
            
            x = (n + 1) * cell_width
            minterm_str = f"m{idx}" if is_minterm else ""
            self._draw_table_cell(x, y, cell_width, cell_height, minterm_str, row_bg, 'Consolas', 10)
    
    def _draw_table_cell(self, x, y, width, height, text, bg_color, font_family, font_size, font_weight=''):
        self.truth_table_canvas.create_rectangle(
            x, y, x + width, y + height,
            fill=bg_color, 
            outline=self.colors['border'], 
            width=1
        )
        self.truth_table_canvas.create_text(
            x + width//2, y + height//2,
            text=text, 
            fill=self.colors['text_dark'],
            font=(font_family, font_size, font_weight)
        )
    
    def _resize_window_to_content(self, content_width, content_height):
        window_width = content_width + 60
        window_height = content_height + 120
        
        self.root.geometry(f"{window_width}x{window_height}")
        
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    def draw_kmap(self, n, minterms):
        self.kmap_canvas.delete("all")
        
        if n <= 2:
            row_vars = 1
        elif n <= 4:
            row_vars = n // 2
        else:
            row_vars = n // 2
        col_vars = n - row_vars

        row_labels = generate_gray_code(row_vars)
        col_labels = generate_gray_code(col_vars)

        cell_size = 60
        label_width = 80
        label_height = 40
        
        total_width = len(col_labels) * cell_size + label_width
        total_height = len(row_labels) * cell_size + label_height
        
        self.kmap_canvas.configure(scrollregion=(0, 0, total_width, total_height))
        
        self._draw_kmap_labels(row_labels, col_labels, cell_size, label_width, label_height)
        self._draw_kmap_cells(row_labels, col_labels, minterms, cell_size, label_width, label_height)
        
        self.kmap_canvas.update_idletasks()
    
    def _draw_kmap_labels(self, row_labels, col_labels, cell_size, label_width, label_height):
        for i, col_label in enumerate(col_labels):
            x = label_width + i * cell_size
            self.kmap_canvas.create_text(
                x + cell_size//2, label_height//2,
                text=col_label, 
                fill=self.colors['text_dark'],
                font=('Consolas', 11, 'bold')
            )
        
        for i, row_label in enumerate(row_labels):
            y = label_height + i * cell_size
            self.kmap_canvas.create_text(
                label_width//2, y + cell_size//2,
                text=row_label, 
                fill=self.colors['text_dark'],
                font=('Consolas', 11, 'bold')
            )
    
    def _draw_kmap_cells(self, row_labels, col_labels, minterms, cell_size, label_width, label_height):
        for i, row_label in enumerate(row_labels):
            for j, col_label in enumerate(col_labels):
                x = label_width + j * cell_size
                y = label_height + i * cell_size
                
                bits = row_label + col_label
                idx = int(bits, 2)
                is_minterm = idx in minterms
                
                cell_bg = self.colors['minterm_bg'] if is_minterm else self.colors['zero_bg']
                
                self.kmap_canvas.create_rectangle(
                    x, y, x + cell_size, y + cell_size,
                    fill=cell_bg, 
                    outline=self.colors['border'], 
                    width=2
                )
                
                value = "1" if is_minterm else "0"
                self.kmap_canvas.create_text(
                    x + cell_size//2, y + cell_size//2,
                    text=value, 
                    fill=self.colors['text_dark'],
                    font=('Consolas', 16, 'bold')
                )
    
    def display_results(self, results_output):
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, results_output)
        self.status_var.set("✅ Results displayed successfully")
        self.notebook.select(2)


def generate_gray_code(n):
    if n == 0:
        return ["0"]
    if n == 1:
        return ["0", "1"]
    
    prev = generate_gray_code(n - 1)
    return ["0" + code for code in prev] + ["1" + code for code in reversed(prev)]


def group_by_ones(minterms, n):
    groups = {}
    for m in minterms:
        bin_m = format(m, f"0{n}b")
        ones = bin_m.count("1")
        groups.setdefault(ones, set()).add(bin_m)
    return groups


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
    
    for g in groups.values():
        for term in g:
            if term not in marked:
                all_terms.add(term)
    
    return new_groups, all_terms


def get_prime_implicants(minterms, n):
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
    minterm_bin = format(minterm, f"0{len(implicant)}b")
    for a, b in zip(implicant, minterm_bin):
        if a != "-" and a != b:
            return False
    return True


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


def find_minimal_cover(prime_implicants, minterms):
    essential = find_essential_prime_implicants(prime_implicants, minterms)
    remaining_minterms = set(minterms)
    
    for epi in essential:
        for m in list(remaining_minterms):
            if covers(epi, m):
                remaining_minterms.remove(m)
    
    if not remaining_minterms:
        return essential
    
    remaining_pis = prime_implicants - essential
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
            for m in list(remaining_minterms):
                if covers(best_pi, m):
                    remaining_minterms.remove(m)
        else:
            break
    
    return selected_pis


def generate_standard_boolean_function(minterms, n):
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
    parts = []
    for i, bit in enumerate(implicant):
        if bit == '1':
            parts.append(f"{chr(65+i)}")
        elif bit == '0':
            parts.append(f"{chr(65+i)}'")
    
    return "·".join(parts) if parts else "1"


def generate_simplified_boolean_function(prime_implicants, n):
    if not prime_implicants:
        return "0"
    
    terms = []
    for pi in prime_implicants:
        expr = implicant_to_expression(pi, n)
        if expr != "1":
            terms.append(expr)
    
    return " + ".join(terms) if terms else "1"


def generate_results_output(n, minterms):
    output = []
    output.append(f"Results for {n} variables with minterms {minterms}")
    output.append("=" * 60)
    output.append("")
    
    standard_function = generate_standard_boolean_function(minterms, n)
    output.append("Standard Boolean Function (SOP):")
    output.append(f"F = {standard_function}")
    output.append("")
    
    prime_implicants = get_prime_implicants(minterms, n)
    essential = find_essential_prime_implicants(prime_implicants, minterms)
    minimal_cover = find_minimal_cover(prime_implicants, minterms)
    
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


def main():
    try:
        print("Boolean Function Simplifier using Quine-McCluskey Algorithm")
        print("=" * 60)
        print("This version will display results in a beautiful GUI window!")
        print("=" * 60)
        
        n = int(input("Enter number of variables: "))
        minterm_input = input("Enter minterms (comma-separated): ")
        minterms = sorted(set(int(x) for x in minterm_input.split(",") if x.strip().isdigit()))

        if not minterms:
            print("No valid minterms provided!")
            return

        print(f"\nNumber of variables: {n}")
        print(f"Minterms: {minterms}")
        print("\nGenerating beautiful GUI display...")
        
        results_output = generate_results_output(n, minterms)
        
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
