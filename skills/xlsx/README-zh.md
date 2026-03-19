# XLSX 技能

> [English](./README.md) | **中文**

## 功能概述

XLSX 技能用于处理电子表格文件,支持打开、读取、编辑和修复 .xlsx、.xlsm、.csv 或 .tsv 文件。适用于添加列、计算公式、格式化、图表制作、数据清理等任务,也可以从零开始创建新的电子表格或从其他数据源转换表格文件格式。

## 主要特性

- 📊 **数据读取与分析**: 使用 pandas 进行强大的数据操作和分析
- 🧮 **公式管理**: 使用 openpyxl 创建和编辑 Excel 公式,保持电子表格的动态性
- 🔄 **公式重算**: 自动重算所有公式并检测错误
- 📈 **财务模型标准**: 遵循行业标准的颜色编码和数字格式规范
- 🎨 **格式化支持**: 完整的字体、颜色、对齐等格式化功能
- 📝 **多格式支持**: 支持 .xlsx、.xlsm、.csv、.tsv 等多种格式

## 适用场景

- 需要读取、编辑或修复现有的电子表格文件
- 从零开始创建新的电子表格
- 在表格文件格式之间进行转换
- 清理或重组混乱的表格数据文件
- 创建财务模型和数据分析报告
- 添加公式、图表和格式化到现有文件

## 使用方法

### 基本用法

#### 数据分析

使用 pandas 进行数据分析和基本操作:

```python
import pandas as pd

# 读取 Excel
df = pd.read_excel('file.xlsx')  # 默认读取第一个工作表
all_sheets = pd.read_excel('file.xlsx', sheet_name=None)  # 读取所有工作表

# 分析数据
df.head()      # 预览数据
df.info()      # 列信息
df.describe()  # 统计信息

# 写入 Excel
df.to_excel('output.xlsx', index=False)
```

#### 创建新文件

使用 openpyxl 创建带有公式和格式的新 Excel 文件:

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = Workbook()
sheet = wb.active

# 添加数据
sheet['A1'] = 'Hello'
sheet['B1'] = 'World'
sheet.append(['Row', 'of', 'data'])

# 添加公式
sheet['B2'] = '=SUM(A1:A10)'

# 格式化
sheet['A1'].font = Font(bold=True, color='FF0000')
sheet['A1'].fill = PatternFill('solid', start_color='FFFF00')
sheet['A1'].alignment = Alignment(horizontal='center')

# 列宽
sheet.column_dimensions['A'].width = 20

wb.save('output.xlsx')
```

#### 编辑现有文件

使用 openpyxl 编辑现有 Excel 文件:

```python
from openpyxl import load_workbook

# 加载现有文件
wb = load_workbook('existing.xlsx')
sheet = wb.active  # 或使用 wb['SheetName'] 指定工作表

# 处理多个工作表
for sheet_name in wb.sheetnames:
    sheet = wb[sheet_name]
    print(f"Sheet: {sheet_name}")

# 修改单元格
sheet['A1'] = 'New Value'
sheet.insert_rows(2)  # 在位置 2 插入行
sheet.delete_cols(3)  # 删除第 3 列

# 添加新工作表
new_sheet = wb.create_sheet('NewSheet')
new_sheet['A1'] = 'Data'

wb.save('modified.xlsx')
```

### 高级用法

#### 公式重算

openpyxl 创建或修改的 Excel 文件包含公式字符串但不包含计算值。使用提供的 `scripts/recalc.py` 脚本重算公式:

```bash
python scripts/recalc.py <excel_file> [timeout_seconds]
```

示例:
```bash
python scripts/recalc.py output.xlsx 30
```

脚本功能:
- 首次运行时自动设置 LibreOffice 宏
- 重算所有工作表中的所有公式
- 扫描所有单元格的 Excel 错误(#REF!、#DIV/0! 等)
- 返回包含详细错误位置和计数的 JSON
- 支持 Linux 和 macOS

#### 财务模型标准

##### 颜色编码标准

除非用户或现有模板另有说明:

- **蓝色文字 (RGB: 0,0,255)**: 硬编码输入和用户将更改的数字
- **黑色文字 (RGB: 0,0,0)**: 所有公式和计算
- **绿色文字 (RGB: 0,128,0)**: 从同一工作簿内其他工作表提取的链接
- **红色文字 (RGB: 255,0,0)**: 到其他文件的外部链接
- **黄色背景 (RGB: 255,255,0)**: 需要关注的关键假设或需要更新的单元格

##### 数字格式标准

- **年份**: 格式化为文本字符串(例如 "2024" 而非 "2,024")
- **货币**: 使用 $#,##0 格式;始终在标题中指定单位("Revenue ($mm)")
- **零**: 使用数字格式将所有零显示为 "-",包括百分比(例如 "$#,##0;($#,##0);-")
- **百分比**: 默认使用 0.0% 格式(一位小数)
- **倍数**: 格式化为 0.0x 用于估值倍数(EV/EBITDA、P/E)
- **负数**: 使用括号 (123) 而非减号 -123

## 配置说明

### LibreOffice 要求

需要安装 LibreOffice 以使用 `scripts/recalc.py` 脚本进行公式重算。脚本会在首次运行时自动配置 LibreOffice,包括在 Unix 套接字受限的沙盒环境中。

## 示例

### 创建财务模型

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
sheet = wb.active

# 设置标题
sheet['A1'] = '项目'
sheet['B1'] = '2024'
sheet['C1'] = '2025'

# 添加数据
sheet['A2'] = '收入'
sheet['B2'] = 1000
sheet['C2'] = 1150

# 添加增长率假设
sheet['A4'] = '增长率'
sheet['B4'] = 0.15

# 使用公式计算 2025 年收入
sheet['C2'] = '=B2*(1+$B$4)'

# 格式化
sheet['B4'].font = Font(color='0000FF')  # 蓝色表示假设
sheet['B4'].fill = PatternFill('solid', start_color='FFFF00')  # 黄色背景

wb.save('financial_model.xlsx')

# 重算公式
# python scripts/recalc.py financial_model.xlsx
```

### 数据清理

```python
import pandas as pd

# 读取混乱的数据
df = pd.read_excel('messy_data.csv')

# 清理数据
df = df.dropna()  # 删除空值
df['date'] = pd.to_datetime(df['date'])  # 转换日期格式
df = df.drop_duplicates()  # 删除重复项

# 保存清理后的数据
df.to_excel('clean_data.xlsx', index=False)
```

## 常见问题

### Q: 为什么需要使用公式而不是在 Python 中计算值?

A: 使用 Excel 公式可以保持电子表格的动态性和可更新性。当源数据更改时,电子表格可以自动重新计算。在 Python 中计算并硬编码值会使电子表格失去这种灵活性。

### Q: 如何处理公式错误?

A: 使用 `scripts/recalc.py` 脚本重算公式并检测错误。脚本会返回 JSON 格式的错误详情,包括错误类型和位置。常见的错误包括:
- `#REF!`: 无效的单元格引用
- `#DIV/0!`: 除以零
- `#VALUE!`: 公式中使用了错误的数据类型
- `#NAME?`: 无法识别的公式名称

### Q: pandas 和 openpyxl 应该如何选择?

A: 
- **pandas**: 适用于数据分析、批量操作和简单的数据导出
- **openpyxl**: 适用于复杂的格式化、公式和 Excel 特定功能

### Q: 如何读取已计算的值而不是公式?

A: 使用 `load_workbook('file.xlsx', data_only=True)` 读取计算值。但请注意,如果使用 `data_only=True` 打开并保存文件,公式将被值替换并永久丢失。

## 许可证

Proprietary. 详见 [LICENSE.txt](./LICENSE.txt)