#!/usr/bin/env python3
"""
Unit tests for Markdown to Excel converter
"""

import unittest
import tempfile
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.markdown_to_excel import (
    MarkdownTableParser,
    ExcelWriter,
    MarkdownToExcel
)


class TestMarkdownTableParser(unittest.TestCase):
    """Test cases for MarkdownTableParser"""
    
    def setUp(self):
        self.parser = MarkdownTableParser()
    
    def test_parse_standard_table(self):
        """Test parsing a standard Markdown table"""
        content = """
| Name | Age | City |
|------|-----|------|
| Alice | 25 | New York |
| Bob | 30 | London |
"""
        tables = self.parser.parse_content(content)
        self.assertEqual(len(tables), 1)
        self.assertEqual(len(tables[0]), 3)
        self.assertEqual(tables[0][0], ['Name', 'Age', 'City'])
        self.assertEqual(tables[0][1], ['Alice', '25', 'New York'])
    
    def test_parse_table_without_outer_pipes(self):
        """Test parsing table without outer pipes"""
        content = """
Name | Age | City
-----|-----|-----
Alice | 25 | New York
Bob | 30 | London
"""
        tables = self.parser.parse_content(content)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0][0], ['Name', 'Age', 'City'])
    
    def test_parse_multiple_tables(self):
        """Test parsing multiple tables"""
        content = """
| Table 1 |
|---------|
| A |
| B |

| Table 2 | Table 3 |
|---------|---------|
| X | Y |
"""
        tables = self.parser.parse_content(content)
        self.assertEqual(len(tables), 2)
    
    def test_parse_empty_cells(self):
        """Test parsing table with empty cells"""
        content = """
| A | B | C |
|---|---|---|
| 1 |   | 3 |
|   | 2 |   |
"""
        tables = self.parser.parse_content(content)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0][1], ['1', '', '3'])
        self.assertEqual(tables[0][2], ['', '2', ''])
    
    def test_no_table_found(self):
        """Test when no table is found"""
        content = "This is just text without any tables."
        tables = self.parser.parse_content(content)
        self.assertEqual(len(tables), 0)


class TestExcelWriter(unittest.TestCase):
    """Test cases for ExcelWriter"""
    
    def setUp(self):
        self.writer = ExcelWriter()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        for file in os.listdir(self.temp_dir):
            os.remove(os.path.join(self.temp_dir, file))
        os.rmdir(self.temp_dir)
    
    def test_write_single_table(self):
        """Test writing a single table to Excel"""
        table = [
            ['Name', 'Age', 'City'],
            ['Alice', '25', 'New York'],
            ['Bob', '30', 'London']
        ]
        output_path = os.path.join(self.temp_dir, 'test.xlsx')
        
        self.writer.write_table(table, output_path, 'TestSheet')
        
        self.assertTrue(os.path.exists(output_path))
        
        import openpyxl
        wb = openpyxl.load_workbook(output_path)
        self.assertIn('TestSheet', wb.sheetnames)
        ws = wb['TestSheet']
        self.assertEqual(ws['A1'].value, 'Name')
        self.assertEqual(ws['B2'].value, '25')
        wb.close()
    
    def test_write_multiple_tables(self):
        """Test writing multiple tables to Excel"""
        tables = [
            [['A', 'B'], ['1', '2']],
            [['X', 'Y'], ['3', '4']]
        ]
        output_path = os.path.join(self.temp_dir, 'test_multi.xlsx')
        
        self.writer.write_tables(tables, output_path, 'Sheet')
        
        self.assertTrue(os.path.exists(output_path))
        
        import openpyxl
        wb = openpyxl.load_workbook(output_path)
        self.assertEqual(len(wb.sheetnames), 2)
        self.assertIn('Sheet1', wb.sheetnames)
        self.assertIn('Sheet2', wb.sheetnames)
        wb.close()


class TestMarkdownToExcel(unittest.TestCase):
    """Test cases for MarkdownToExcel converter"""
    
    def setUp(self):
        self.converter = MarkdownToExcel()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        for file in os.listdir(self.temp_dir):
            os.remove(os.path.join(self.temp_dir, file))
        os.rmdir(self.temp_dir)
    
    def test_convert_file(self):
        """Test converting a Markdown file to Excel"""
        input_content = """
| Name | Age |
|------|-----|
| Alice | 25 |
| Bob | 30 |
"""
        input_path = os.path.join(self.temp_dir, 'input.md')
        output_path = os.path.join(self.temp_dir, 'output.xlsx')
        
        with open(input_path, 'w', encoding='utf-8') as f:
            f.write(input_content)
        
        self.converter.convert_file(input_path, output_path)
        
        self.assertTrue(os.path.exists(output_path))
    
    def test_convert_string(self):
        """Test converting Markdown string to Excel"""
        markdown_text = """
| A | B |
|---|---|
| 1 | 2 |
"""
        output_path = os.path.join(self.temp_dir, 'output.xlsx')
        
        self.converter.convert_string(markdown_text, output_path)
        
        self.assertTrue(os.path.exists(output_path))
    
    def test_validate_table(self):
        """Test table validation"""
        valid_table = [
            ['Name', 'Age'],
            ['Alice', '25']
        ]
        is_valid, message = self.converter.validate_table(valid_table)
        self.assertTrue(is_valid)
        
        invalid_table = [['Name']]
        is_valid, message = self.converter.validate_table(invalid_table)
        self.assertFalse(is_valid)
    
    def test_no_tables_error(self):
        """Test error when no tables are found"""
        input_path = os.path.join(self.temp_dir, 'input.md')
        output_path = os.path.join(self.temp_dir, 'output.xlsx')
        
        with open(input_path, 'w', encoding='utf-8') as f:
            f.write("No tables here!")
        
        with self.assertRaises(ValueError) as context:
            self.converter.convert_file(input_path, output_path)
        
        self.assertIn("No valid Markdown tables", str(context.exception))


if __name__ == '__main__':
    unittest.main()
