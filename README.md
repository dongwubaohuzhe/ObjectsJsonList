# JSON Objects List Combiner

A Python project that combines "objects" lists from multiple JSON objects in a file into a single consolidated list.

## Features

- Reads JSON objects from a file (one JSON object per line)
- Extracts the "objects" list from each JSON object
- Combines all "objects" lists into a single list
- Saves the combined result to an output file
- Provides detailed error handling and validation
- Supports custom output file paths
- Optional object count reporting

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Setup

### Option 1: Automatic Setup (Recommended)

Run the setup script to create and configure a virtual environment:

```bash
./setup_venv.sh
```

This will:
- Create a Python virtual environment in the `venv` directory
- Activate the virtual environment
- Install any required packages (none currently needed)

### Option 2: Manual Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```

2. Activate the virtual environment:
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install requirements (optional, no external deps currently):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

```bash
python combine_objects.py input_file.jsonl
```

This will read `input_file.jsonl` and save the combined objects to `combined_objects.json`.

### Advanced Usage

```bash
# Specify custom output file
python combine_objects.py input_file.jsonl -o my_output.json

# Show object counts
python combine_objects.py input_file.jsonl --print-count

# Combine both options
python combine_objects.py input_file.jsonl -o result.json --print-count
```

### Command Line Options

- `input_file`: Path to the input file containing JSON objects (required)
- `-o, --output`: Output file path (default: `combined_objects.json`)
- `--print-count`: Print the count of objects in each JSON and the total

## Input File Format

The input file should contain JSON objects separated by newlines. The script is flexible and can handle:

- JSON objects on consecutive lines
- JSON objects separated by multiple newlines  
- JSON objects separated by spaces and whitespace
- Mixed separation patterns

Each JSON object must have an "objects" property that contains a list.

Example input file:
```jsonl
{"id": 1, "source": "dataset1", "objects": [{"name": "apple", "type": "fruit"}, {"name": "banana", "type": "fruit"}]}



{"id": 2, "source": "dataset2", "objects": [{"name": "car", "type": "vehicle"}, {"name": "bike", "type": "vehicle"}]}


    
{"id": 3, "source": "dataset3", "objects": [{"name": "book", "type": "literature"}]}
```

## Output Format

The output is a JSON file containing a single array with all combined objects:

```json
[
  {"name": "apple", "type": "fruit"},
  {"name": "banana", "type": "fruit"},
  {"name": "car", "type": "vehicle"},
  {"name": "bike", "type": "vehicle"}
]
```

## Example

Try the included example:

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate

# Run with example data
python combine_objects.py example_input.jsonl --print-count

# Check the output
cat combined_objects.json
```

## Error Handling

The script handles several error conditions:

- **File not found**: If the input file doesn't exist
- **Invalid JSON**: If any line contains malformed JSON
- **Missing "objects" property**: Warnings for JSON objects without "objects" property
- **Invalid "objects" type**: Warnings if "objects" is not a list
- **Output file errors**: If the output file cannot be written

## Deactivating Virtual Environment

When you're done working with the project:

```bash
deactivate
```

## Project Structure

```
ObjectsJsonList/
├── combine_objects.py    # Main Python script
├── requirements.txt      # Python dependencies (currently empty)
├── setup_venv.sh        # Virtual environment setup script
├── example_input.jsonl  # Example input file for testing
├── README.md           # This file
└── venv/               # Virtual environment (created after setup)
```
