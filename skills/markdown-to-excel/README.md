# Markdown to Excel Converter

一个强大的Markdown表格转Excel工具，支持标准Markdown表格语法和常见格式变体。

## 功能特性

- ✅ 准确识别并解析标准Markdown表格语法（表头、分隔线、表格内容）
- ✅ 支持常见的Markdown表格格式变体
- ✅ 将解析后的表格数据转换为标准Excel文件格式（.xlsx）
- ✅ 保持表格结构、数据内容和基本格式的完整性
- ✅ 命令行接口，操作简单便捷
- ✅ 完善的错误处理机制，识别并提示无效的Markdown表格格式
- ✅ 支持单个文件中的多个表格
- ✅ 自动调整列宽，优化显示效果
- ✅ 支持表头加粗和居中对齐

## 安装

### 前置要求

- Python 3.7 或更高版本

### 安装依赖

```bash
pip install -r requirements.txt
```

依赖包包括：
- `openpyxl` - 用于创建和操作Excel文件
- `pandas` - 用于数据处理（可选）

## 使用方法

### 命令行使用

#### 基本用法

```bash
python scripts/markdown_to_excel.py input.md output.xlsx
```

#### 指定工作表名称

```bash
python scripts/markdown_to_excel.py input.md output.xlsx --sheet-name "我的表格"
```

#### 处理多个表格（每个表格创建单独的工作表）

```bash
python scripts/markdown_to_excel.py input.md output.xlsx --multi-sheet
```

#### 显示详细处理信息

```bash
python scripts/markdown_to_excel.py input.md output.xlsx --verbose
```

#### 查看帮助信息

```bash
python scripts/markdown_to_excel.py --help
```

### Python API 使用

#### 基本转换

```python
from scripts.markdown_to_excel import MarkdownToExcel

converter = MarkdownToExcel()
converter.convert_file("input.md", "output.xlsx")
```

#### 转换多个表格

```python
converter = MarkdownToExcel()
converter.convert_file("input.md", "output.xlsx", multi_sheet=True)
```

#### 从字符串转换

```python
markdown_text = """
| 姓名 | 年龄 | 城市 |
|------|------|------|
| 张三 | 25 | 北京 |
| 李四 | 30 | 上海 |
"""

converter = MarkdownToExcel()
converter.convert_string(markdown_text, "output.xlsx")
```

#### 验证表格

```python
converter = MarkdownToExcel()

# 验证表格格式
is_valid, message = converter.validate_table(table)
if is_valid:
    print("表格格式正确")
else:
    print(f"表格格式错误: {message}")
```

## Markdown表格语法支持

### 标准格式

```markdown
| 姓名 | 年龄 | 城市 |
|------|------|------|
| 张三 | 25 | 北京 |
| 李四 | 30 | 上海 |
```

### 无外管道格式

```markdown
姓名 | 年龄 | 城市
-----|------|------
张三 | 25 | 北京
李四 | 30 | 上海
```

### 对齐方式

```markdown
| 左对齐 | 居中对齐 | 右对齐 |
|:-------|:--------:|-------:|
| 数据A | 数据B | 数据C |
```

### 空单元格

```markdown
| 姓名 | 年龄 | 邮箱 |
|------|------|------|
| 张三 | 25 |  |
| 李四 |  | li@example.com |
```

## 示例

### 示例 1: 标准表格

输入文件 `standard_table.md`:

```markdown
| 姓名 | 年龄 | 城市 | 职业 |
|------|------|------|------|
| 张三 | 25 | 北京 | 工程师 |
| 李四 | 30 | 上海 | 设计师 |
| 王五 | 28 | 广州 | 产品经理 |
```

转换命令:

```bash
python scripts/markdown_to_excel.py examples/standard_table.md output.xlsx
```

### 示例 2: 多个表格

输入文件 `multiple_tables.md` 包含多个表格，使用 `--multi-sheet` 选项:

```bash
python scripts/markdown_to_excel.py examples/multiple_tables.md output.xlsx --multi-sheet
```

每个表格将创建一个单独的工作表。

### 示例 3: 高级格式

输入文件 `advanced_table.md` 包含对齐和空单元格:

```bash
python scripts/markdown_to_excel.py examples/advanced_table.md output.xlsx --verbose
```

## 错误处理

工具会检测并提示以下错误：

- ❌ 无效的Markdown表格语法
- ❌ 缺少表头
- ❌ 分隔线格式错误
- ❌ 列数不一致
- ❌ 文件I/O错误
- ❌ 无效的Excel工作表名称

### 错误示例

```bash
# 如果输入文件不包含有效表格
$ python scripts/markdown_to_excel.py invalid.md output.xlsx
Error: No valid Markdown tables found in the input file

# 如果输入文件不存在
$ python scripts/markdown_to_excel.py nonexistent.md output.xlsx
Error: Input file 'nonexistent.md' does not exist
```

## 测试

运行单元测试：

```bash
python scripts/test_markdown_to_excel.py
```

测试覆盖：
- Markdown表格解析
- Excel文件生成
- 多表格处理
- 错误处理
- 边界情况

## 项目结构

```
markdown-to-excel/
├── SKILL.md                      # 技能文档
├── README.md                     # 本文件
├── LICENSE.txt                   # 许可证
├── requirements.txt              # 依赖包
├── scripts/
│   ├── markdown_to_excel.py     # 主程序
│   └── test_markdown_to_excel.py # 单元测试
└── examples/
    ├── standard_table.md         # 标准表格示例
    ├── multiple_tables.md        # 多表格示例
    └── advanced_table.md         # 高级格式示例
```

## 技术细节

### MarkdownTableParser

负责解析Markdown表格，支持：
- 标准表格语法
- 无外管道格式
- 对齐标记识别
- 空单元格处理
- 多表格提取

### ExcelWriter

负责生成Excel文件，特性：
- 使用openpyxl库
- 自动调整列宽
- 表头加粗和居中
- 单元格边框
- 文本自动换行
- 多工作表支持

### MarkdownToExcel

主转换类，整合解析和写入功能：
- 文件转换
- 字符串转换
- 表格验证
- 错误处理

## 常见问题

### Q: 支持哪些Markdown表格格式？

A: 支持标准格式（带外管道）、无外管道格式、对齐格式以及空单元格。

### Q: 如何处理包含中文的表格？

A: 工具完全支持中文和其他Unicode字符，使用UTF-8编码读取和写入。

### Q: 可以转换非常大的表格吗？

A: 可以，工具使用流式处理，能够处理大型表格。但对于特别大的文件，建议分批处理。

### Q: 生成的Excel文件可以编辑吗？

A: 可以，生成的Excel文件是标准的.xlsx格式，可以在任何支持Excel的软件中打开和编辑。

### Q: 如何在代码中使用？

A: 参见上面的"Python API 使用"部分，提供了完整的API文档和示例。

## 贡献

欢迎提交问题和改进建议！

## 许可证

本工具采用专有许可证，详见 [LICENSE.txt](LICENSE.txt)。

## 更新日志

### v1.0.0 (2026-02-07)

- ✨ 初始版本发布
- ✅ 支持标准Markdown表格解析
- ✅ 支持Excel文件生成
- ✅ 命令行接口
- ✅ 完善的错误处理
- ✅ 单元测试覆盖
- ✅ 详细的使用文档
