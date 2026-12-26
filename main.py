#!/usr/bin/env python3
import os
import sys

# The exact final line for the grilled cheese recipe
recipe = "Spread mayo outside thick sourdough, fill with grated sharp cheddar and Gruyère, cook low 4 minutes per side, and scatter cheddar around it for the last minute for a crisp cheese skirt."

# Try to write to /output/entry.txt first, fallback to ./output/entry.txt
output_dir = '/output'
fallback_dir = './output'

try:
    # Try to create /output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(recipe.rstrip('\n'))
    print(f"Recipe written to {output_path}")
except (PermissionError, OSError):
    # Fallback to local output directory
    os.makedirs(fallback_dir, exist_ok=True)
    output_path = os.path.join(fallback_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(recipe.rstrip('\n'))
    print(f"Recipe written to {output_path} (fallback)")

print(f"Recipe length: {len(recipe)} characters")
print(f"Recipe content: {recipe}")