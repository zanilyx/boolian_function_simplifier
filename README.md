# 🔬 Boolean Function Simplifier

A powerful Python application that implements the **Quine-McCluskey algorithm** for boolean function simplification with a beautiful hybrid CLI input and GUI output approach.

## ✨ Features

- **🔧 CLI Input**: Simple command-line interface for entering variables and minterms
- **🎨 Beautiful GUI**: Modern dark theme with green accents for displaying results
- **📊 Truth Table**: Interactive, scrollable truth table with custom styling
- **🗺️ K-Map Visualization**: Sleek Karnaugh map display like a tic-tac-toe table
- **📝 Detailed Results**: Complete analysis including prime implicants and minimal cover
- **📱 Responsive Design**: Automatic window sizing and scrollable content
- **🎯 Professional Output**: Clean, formatted results for easy understanding

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- Tkinter (usually included with Python)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/zanilyx/boolean-function-simplifier.git
cd boolean-function-simplifier
```

2. Run the application:
```bash
python boolean_function_simplifier.py
```

### Usage Example

1. **Enter the number of variables** (e.g., `3`)
2. **Enter minterms** separated by commas (e.g., `0,1,2,5`)
3. **View results** in the beautiful GUI window with three tabs:
   - 📊 **Truth Table**: Complete truth table with minterm highlighting
   - 🗺️ **K-Map**: Visual Karnaugh map representation
   - 🎯 **Results**: Detailed analysis and simplified functions

## 🧮 Algorithm Details

### Quine-McCluskey Algorithm

The application implements the complete Quine-McCluskey algorithm:

1. **Minterm Grouping**: Groups minterms by the number of 1s in their binary representation
2. **Term Combination**: Combines terms that differ by exactly one bit
3. **Prime Implicant Generation**: Identifies terms that cannot be combined further
4. **Essential Prime Implicant Detection**: Finds uniquely covering implicants
5. **Minimal Cover**: Uses a greedy approach to find the smallest cover

### Boolean Function Generation

- **Standard Form**: Generates the complete sum-of-products (SOP) expression
- **Simplified Form**: Provides the minimized boolean function
- **Variable Naming**: Uses A, B, C, D... instead of V0, V1, V2...

## 🎨 GUI Features

### Color Scheme
- **Dark Theme**: Professional dark background (`#1e1e1e`)
- **Green Accents**: Modern green highlights (`#4CAF50`)
- **Beige Tables**: Warm table backgrounds (`#f5f5dc`)
- **Black Borders**: Clean, crisp cell borders (`#000000`)

### Interactive Elements
- **Scrollable Tables**: Handle large boolean functions gracefully
- **Auto-sizing Windows**: Automatically adjust to content size
- **Tabbed Interface**: Organized view of different result types
- **Status Bar**: Real-time feedback on operations

## 📁 Project Structure

```
boolean-function-simplifier/
├── boolean_function_simplifier.py    # Main application file
├── LICENSE               # MIT License
├── README.md            # This file
└── requirements.txt     # Python dependencies
```

## 🔧 Technical Implementation

### Core Classes
- **`BooleanFunctionGUI`**: Main GUI class managing the interface
- **Modular Design**: Separated concerns for truth table, K-map, and results

### Key Functions
- **`generate_gray_code()`**: Generates Gray code sequences for K-map labels
- **`get_prime_implicants()`**: Core Quine-McCluskey implementation
- **`find_minimal_cover()`**: Greedy algorithm for minimal cover
- **`generate_simplified_boolean_function()`**: Final boolean expression generation

### GUI Components
- **Tkinter Canvas**: Custom drawing for tables and K-maps
- **Scrollbars**: Horizontal and vertical scrolling support
- **Notebook Widget**: Tabbed interface for different views
- **ScrolledText**: Scrollable text display for results

## 📚 Use Cases

- **Digital Logic Design**: Boolean function minimization for circuit design
- **Computer Science Education**: Learning Quine-McCluskey algorithm
- **Engineering Projects**: Logic optimization and analysis
- **Research**: Boolean algebra research and development

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Quine-McCluskey Algorithm**: The mathematical foundation of this application
- **Open Source Community and my DDCO Professor**: For inspiration and best practices


## 🔄 Version History

- **v1.0.0**: Initial release with full Quine-McCluskey implementation
- **Features**: CLI input, GUI output, truth table, K-map, results display
- **UI**: Dark theme, scrollable tables, auto-sizing windows

---


