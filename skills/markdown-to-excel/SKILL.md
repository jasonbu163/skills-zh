---
name: markdown-to-excel
description: Convert Markdown tables to Excel format (.xlsx). Supports standard Markdown table syntax and common variants, with error handling and validation.
license: Proprietary. LICENSE.txt has complete terms
---

# Markdown to Excel Converter

## Overview

This tool converts Markdown tables to Excel (.xlsx) format. It supports standard Markdown table syntax, common format variants, and provides comprehensive error handling.

## Features

- Parse standard Markdown tables with headers, separators, and content
- Support for common Markdown table format variants
- Convert to Excel (.xlsx) format preserving structure and data
- Command-line interface for easy use
- Error handling and validation for invalid formats
- Support for multiple tables in a single file

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Convert a Markdown file to Excel
python scripts/markdown_to_excel.py input.md output.xlsx

# Convert with custom sheet name
python scripts/markdown_to_excel.py input.md output.xlsx --sheet-name "My Table"

# Process multiple tables (each table becomes a separate sheet)
python scripts/markdown_to_excel.py input.md output.xlsx --multi-sheet
```

## Markdown Table Syntax

### Standard Format

```markdown
| Name  | Age | City     |
|-------|-----|----------|
| Alice | 25  | New York |
| Bob   | 30  | London   |
```

### Supported Variants

- **Without outer pipes**:
  ```markdown
  Name  | Age | City
  ----- | --- | ------
  Alice | 25  | New York
  ```

- **Mixed alignment**:
  ```markdown
  | Left | Center | Right |
  |:-----|:------:|------:|
  | A    | B      | C     |
  ```

- **Empty cells**:
  ```markdown
  | A | B | C |
  |---|---|---|
  | 1 |   | 3 |
  ```

## Usage Examples

### Basic Conversion

```python
from scripts.markdown_to_excel import MarkdownToExcel

converter = MarkdownToExcel()
converter.convert_file("input.md", "output.xlsx")
```

### Convert Multiple Tables

```python
converter = MarkdownToExcel()
converter.convert_file("input.md", "output.xlsx", multi_sheet=True)
```

### Convert from String

```python
markdown_text = """
| Name | Age |
|------|-----|
| Alice | 25 |
"""

converter = MarkdownToExcel()
converter.convert_string(markdown_text, "output.xlsx")
```

## Command-Line Options

```
usage: markdown_to_excel.py [-h] [--sheet-name SHEET_NAME] [--multi-sheet]
                            [--verbose]
                            input output

positional arguments:
  input                 Input Markdown file path
  output                Output Excel file path

optional arguments:
  -h, --help            show this help message and exit
  --sheet-name SHEET_NAME
                        Name for the Excel sheet (default: "Sheet1")
  --multi-sheet         Create separate sheets for each table
  --verbose             Show detailed processing information
```

## Error Handling

The tool provides clear error messages for:

- Invalid Markdown table syntax
- Missing table headers
- Malformed separator lines
- File I/O errors
- Invalid Excel sheet names

## Requirements

- Python 3.7+
- openpyxl
- pandas (optional, for advanced features)

See requirements.txt for complete list.
