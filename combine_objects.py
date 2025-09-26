#!/usr/bin/env python3
"""
JSON Objects List Combiner

This script reads a file containing multiple JSON objects separated by newlines,
extracts the "objects" list from each JSON, and combines them into a single list.
Handles JSON objects separated by multiple newlines, spaces, or other whitespace.
"""

import json
import argparse
import sys
from typing import List, Dict, Any


def read_json_lines(file_path: str) -> List[Dict[str, Any]]:
    """
    Read JSON objects from a file where JSON objects can be separated by 
    multiple newlines, spaces, or other whitespace.
    
    Args:
        file_path: Path to the input file
        
    Returns:
        List of parsed JSON objects
        
    Raises:
        FileNotFoundError: If the input file doesn't exist
        json.JSONDecodeError: If any JSON object is invalid
    """
    json_objects = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        # Split content into potential JSON chunks
        # First, try to split by common patterns that might separate JSON objects
        potential_jsons = []
        
        # Split by multiple newlines first
        chunks = content.split('\n')
        current_chunk = ""
        
        for chunk in chunks:
            chunk = chunk.strip()
            if not chunk:  # Empty line
                if current_chunk.strip():
                    potential_jsons.append(current_chunk.strip())
                    current_chunk = ""
                continue
            
            # If we have a current chunk and this chunk starts with '{', 
            # it's likely a new JSON object
            if current_chunk.strip() and chunk.startswith('{'):
                potential_jsons.append(current_chunk.strip())
                current_chunk = chunk
            else:
                # Continue building the current chunk
                if current_chunk:
                    current_chunk += " " + chunk
                else:
                    current_chunk = chunk
        
        # Don't forget the last chunk
        if current_chunk.strip():
            potential_jsons.append(current_chunk.strip())
        
        # Now try to parse each potential JSON
        for i, json_str in enumerate(potential_jsons):
            if not json_str:
                continue
                
            try:
                json_obj = json.loads(json_str)
                json_objects.append(json_obj)
            except json.JSONDecodeError as e:
                print(f"Error parsing JSON object {i+1}: {e}")
                print(f"Problematic JSON string: {json_str[:100]}...")
                sys.exit(1)
                    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
        
    return json_objects


def combine_objects_lists(json_objects: List[Dict[str, Any]]) -> List[Any]:
    """
    Extract and combine "objects" lists from multiple JSON objects.
    
    Args:
        json_objects: List of JSON objects, each expected to have an "objects" property
        
    Returns:
        Combined list of all objects
    """
    combined_objects = []
    
    for i, json_obj in enumerate(json_objects):
        if "objects" not in json_obj:
            print(f"Warning: JSON object at index {i} does not have 'objects' property. Skipping.")
            continue
            
        objects_list = json_obj["objects"]
        if not isinstance(objects_list, list):
            print(f"Warning: 'objects' property at index {i} is not a list. Skipping.")
            continue
            
        combined_objects.extend(objects_list)
        
    return combined_objects


def save_combined_objects(combined_objects: List[Any], output_path: str) -> None:
    """
    Save the combined objects list to a JSON file.
    
    Args:
        combined_objects: The combined list of objects
        output_path: Path to the output file
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            json.dump(combined_objects, file, indent=2, ensure_ascii=False)
        print(f"Combined objects saved to: {output_path}")
    except Exception as e:
        print(f"Error saving output file: {e}")
        sys.exit(1)


def main():
    """Main function to handle command line arguments and orchestrate the process."""
    parser = argparse.ArgumentParser(
        description="Combine 'objects' lists from multiple JSON objects in a file."
    )
    parser.add_argument(
        "input_file",
        help="Path to input file containing JSON objects (one per line)"
    )
    parser.add_argument(
        "-o", "--output",
        default="combined_objects.json",
        help="Output file path (default: combined_objects.json)"
    )
    parser.add_argument(
        "--print-count",
        action="store_true",
        help="Print the count of objects in each JSON and the total"
    )
    
    args = parser.parse_args()
    
    # Read JSON objects from file
    print(f"Reading JSON objects from: {args.input_file}")
    json_objects = read_json_lines(args.input_file)
    print(f"Found {len(json_objects)} JSON objects")
    
    # Combine objects lists
    print("Combining 'objects' lists...")
    combined_objects = combine_objects_lists(json_objects)
    
    if args.print_count:
        print("\nObject counts:")
        for i, json_obj in enumerate(json_objects):
            if "objects" in json_obj and isinstance(json_obj["objects"], list):
                count = len(json_obj["objects"])
                print(f"  JSON {i+1}: {count} objects")
        print(f"  Total combined: {len(combined_objects)} objects")
    
    print(f"Combined {len(combined_objects)} objects total")
    
    # Save combined objects
    save_combined_objects(combined_objects, args.output)
    print("Process completed successfully!")


if __name__ == "__main__":
    main()
