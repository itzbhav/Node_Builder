#!/usr/bin/env python3
import re

# Read the file
with open('backend/services/master_claude_generator.py', 'r') as f:
    content = f.read()

# Fix all indentation - convert any leading spaces to proper 4-space indents
lines = content.split('\n')
fixed_lines = []
inside_triple_quote = False
quote_count = 0

for line in lines:
    # Track if we're inside a triple-quoted string
    if '"""' in line or "'''" in line:
        quote_count = line.count('"""') + line.count("'''")
        if quote_count % 2 == 1:
            inside_triple_quote = not inside_triple_quote
    
    # Don't fix indentation inside strings
    if inside_triple_quote and not ('"""' in line or "'''" in line):
        fixed_lines.append(line)
        continue
    
    # Count leading spaces
    stripped = line.lstrip()
    if stripped == '':
        fixed_lines.append('')
        continue
    
    spaces = len(line) - len(stripped)
    
    # Convert to proper 4-space indentation
    if spaces > 0:
        # Round to nearest multiple of 4
        indent_level = (spaces + 1) // 2  # Convert pairs of spaces to indent levels
        if spaces <= 2:
            indent_level = 1
        elif spaces <= 6:
            indent_level = 1
        elif spaces <= 10:
            indent_level = 2
        elif spaces <= 14:
            indent_level = 3
        elif spaces <= 18:
            indent_level = 4
        elif spaces <= 22:
            indent_level = 5
        else:
            indent_level = spaces // 4
        
        new_line = '    ' * indent_level + stripped
    else:
        new_line = line
    
    fixed_lines.append(new_line)

# Write back
with open('backend/services/master_claude_generator.py', 'w') as f:
    f.write('\n'.join(fixed_lines))

print("Fixed indentation in master_claude_generator.py")