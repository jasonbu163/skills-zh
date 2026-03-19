#!/usr/bin/env python3
"""
Markdown to Excel Converter
Converts Markdown tables to Excel (.xlsx) format
"""

import re
import sys
import argparse
from pathlib import Path
from typing import List, Optional, Tuple
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter


class MarkdownTableParser:
    """Parser for Markdown tables"""
    
    def __init__(self):
        self.table_pattern = re.compile(
            r'^(\|?[^|\n]+\|)+\s*$',
            re.MULTILINE
        )
        self.separator_pattern = re.compile(
            r'^(\|?[:\-\|]+\|)+\s*$'
        )
    
    def parse_file(self, filepath: str) -> List[List[List[str]]]:
        """Parse all tables from a Markdown file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return self.parse_content(content)
    
    def parse_content(self, content: str) -> List[List[List[str]]]:
        """Parse all tables from Markdown content"""
        tables = []
        lines = content.split('\n')
        i = 0
        
        while i < len(lines):
            table = self._try_parse_table(lines, i)
            if table:
                tables.append(table)
                i += len(table) + 1
            else:
                i += 1
        
        return tables
    
    def _try_parse_table(self, lines: List[str], start_idx: int) -> Optional[List[List[str]]]:
        """Try to parse a table starting at the given index"""
        if start_idx >= len(lines):
            return None
        
        header_line = lines[start_idx].strip()
        if not header_line or not self._is_table_line(header_line):
            return None
        
        header = self._parse_row(header_line)
        
        if start_idx + 1 >= len(lines):
            return None
        
        separator_line = lines[start_idx + 1].strip()
        if not self._is_separator_line(separator_line):
            return None
        
        table = [header]
        i = start_idx + 2
        
        while i < len(lines):
            line = lines[i].strip()
            if not line or not self._is_table_line(line):
                break
            table.append(self._parse_row(line))
            i += 1
        
        if len(table) < 2:
            return None
        
        return table
    
    def _is_table_line(self, line: str) -> bool:
        """Check if a line is a valid table row"""
        return '|' in line or self._count_columns(line) > 1
    
    def _is_separator_line(self, line: str) -> bool:
        """Check if a line is a valid separator line"""
        if not line:
            return False
        
        parts = [p.strip() for p in line.split('|')]
        parts = [p for p in parts if p]
        
        if not parts:
            return False
        
        for part in parts:
            if not re.match(r'^:?-+:?$', part):
                return False
        
        return True
    
    def _parse_row(self, line: str) -> List[str]:
        """Parse a single table row"""
        line = line.strip()
        
        if line.startswith('|'):
            line = line[1:]
        if line.endswith('|'):
            line = line[:-1]
        
        cells = [cell.strip() for cell in line.split('|')]
        
        return cells
    
    def _count_columns(self, line: str) -> int:
        """Count the number of columns in a line"""
        return len([p for p in line.split('|') if p.strip()])


class ExcelWriter:
    """Writer for Excel files"""
    
    def __init__(self):
        self.thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    
    def write_table(self, table: List[List[str]], filepath: str, 
                    sheet_name: str = "Sheet1") -> None:
        """Write a single table to an Excel file"""
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = sheet_name
        
        self._write_table_to_sheet(ws, table)
        
        wb.save(filepath)
    
    def write_tables(self, tables: List[List[List[str]]], filepath: str,
                     base_sheet_name: str = "Sheet") -> None:
        """Write multiple tables to an Excel file, each in a separate sheet"""
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        
        for i, table in enumerate(tables):
            sheet_name = f"{base_sheet_name}{i+1}"
            ws = wb.create_sheet(title=sheet_name)
            self._write_table_to_sheet(ws, table)
        
        wb.save(filepath)
    
    def _write_table_to_sheet(self, ws, table: List[List[str]]) -> None:
        """Write a table to a worksheet"""
        for row_idx, row in enumerate(table, start=1):
            for col_idx, cell_value in enumerate(row, start=1):
                cell = ws.cell(row=row_idx, column=col_idx, value=cell_value)
                
                if row_idx == 1:
                    cell.font = Font(bold=True)
                    cell.alignment = Alignment(horizontal='center')
                
                cell.border = self.thin_border
                cell.alignment = Alignment(vertical='center', wrap_text=True)
        
        self._auto_fit_columns(ws)
    
    def _auto_fit_columns(self, ws) -> None:
        """Auto-fit column widths"""
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            
            for cell in column:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width


class MarkdownToExcel:
    """Main converter class"""
    
    def __init__(self):
        self.parser = MarkdownTableParser()
        self.writer = ExcelWriter()
    
    def convert_file(self, input_path: str, output_path: str,
                     sheet_name: str = "Sheet1", multi_sheet: bool = False,
                     verbose: bool = False) -> None:
        """Convert a Markdown file to Excel"""
        if verbose:
            print(f"Parsing {input_path}...")
        
        tables = self.parser.parse_file(input_path)
        
        if not tables:
            raise ValueError("No valid Markdown tables found in the input file")
        
        if verbose:
            print(f"Found {len(tables)} table(s)")
        
        if multi_sheet and len(tables) > 1:
            self.writer.write_tables(tables, output_path, sheet_name)
        else:
            self.writer.write_table(tables[0], output_path, sheet_name)
        
        if verbose:
            print(f"Successfully converted to {output_path}")
    
    def convert_string(self, markdown_text: str, output_path: str,
                       sheet_name: str = "Sheet1") -> None:
        """Convert Markdown text to Excel"""
        tables = self.parser.parse_content(markdown_text)
        
        if not tables:
            raise ValueError("No valid Markdown tables found in the input text")
        
        self.writer.write_table(tables[0], output_path, sheet_name)
    
    def validate_table(self, table: List[List[str]]) -> Tuple[bool, str]:
        """Validate a parsed table"""
        if not table:
            return False, "Table is empty"
        
        if len(table) < 2:
            return False, "Table must have at least a header and one row"
        
        header = table[0]
        if not header:
            return False, "Header is empty"
        
        num_columns = len(header)
        
        for i, row in enumerate(table, start=1):
            if len(row) != num_columns:
                return False, f"Row {i} has {len(row)} columns, expected {num_columns}"
        
        return True, "Table is valid"


def main():
    """Main entry point for command-line usage"""
    parser = argparse.ArgumentParser(
        description='Convert Markdown tables to Excel format',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.md output.xlsx
  %(prog)s input.md output.xlsx --sheet-name "My Table"
  %(prog)s input.md output.xlsx --multi-sheet --verbose
        """
    )
    
    parser.add_argument('input', help='Input Markdown file path')
    parser.add_argument('output', help='Output Excel file path')
    parser.add_argument('--sheet-name', default='Sheet1',
                        help='Name for the Excel sheet (default: Sheet1)')
    parser.add_argument('--multi-sheet', action='store_true',
                        help='Create separate sheets for each table')
    parser.add_argument('--verbose', action='store_true',
                        help='Show detailed processing information')
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    output_path = Path(args.output)
    
    if not input_path.exists():
        print(f"Error: Input file '{input_path}' does not exist", file=sys.stderr)
        sys.exit(1)
    
    if input_path.suffix.lower() not in ['.md', '.markdown', '.txt']:
        print(f"Warning: Input file does not have a standard Markdown extension", 
              file=sys.stderr)
    
    try:
        converter = MarkdownToExcel()
        converter.convert_file(
            str(input_path),
            str(output_path),
            sheet_name=args.sheet_name,
            multi_sheet=args.multi_sheet,
            verbose=args.verbose
        )
        print(f"Successfully converted '{input_path}' to '{output_path}'")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
