# PDF 处理技能

> [English](./SKILL.md) | **中文**

## 功能概述

PDF 技能提供了全面的 PDF 文件处理能力，包括读取和提取文本/表格、合并或拆分 PDF、旋转页面、添加水印、创建新 PDF、填写 PDF 表单、加密/解密 PDF、提取图片以及对扫描的 PDF 进行 OCR 识别等操作。

## 主要特性

- 🎯 **文本提取**：从 PDF 中提取文本和表格数据
- 🔧 **文件操作**：合并、拆分、旋转、裁剪 PDF 页面
- 📚 **表单处理**：填写可填写的 PDF 表单，支持文本框、复选框、单选按钮等
- 🔒 **安全保护**：添加密码保护和权限控制
- 🖼️ **图像处理**：提取 PDF 中的图片，将 PDF 转换为图片
- 📝 **创建 PDF**：使用 Python 或 JavaScript 创建新的 PDF 文档
- 🔍 **OCR 识别**：对扫描的 PDF 进行光学字符识别，使其可搜索

## 适用场景

- 需要批量处理 PDF 文档
- 从 PDF 中提取结构化数据（表格、表单）
- 自动化填写 PDF 表单
- 将扫描的文档转换为可编辑文本
- 合并或拆分大型 PDF 文件
- 为 PDF 添加水印或保护措施

## 使用方法

### 基本用法

#### 读取 PDF 信息

```python
from pypdf import PdfReader

# 读取 PDF
reader = PdfReader("document.pdf")
print(f"总页数: {len(reader.pages)}")

# 提取文本
text = ""
for page in reader.pages:
    text += page.extract_text()
```

#### 合并多个 PDF

```python
from pypdf import PdfWriter, PdfReader

writer = PdfWriter()
for pdf_file in ["doc1.pdf", "doc2.pdf", "doc3.pdf"]:
    reader = PdfReader(pdf_file)
    for page in reader.pages:
        writer.add_page(page)

with open("merged.pdf", "wb") as output:
    writer.write(output)
```

#### 拆分 PDF

```python
reader = PdfReader("input.pdf")
for i, page in enumerate(reader.pages):
    writer = PdfWriter()
    writer.add_page(page)
    with open(f"page_{i+1}.pdf", "wb") as output:
        writer.write(output)
```

### 高级用法

#### 提取表格数据

```python
import pdfplumber
import pandas as pd

with pdfplumber.open("document.pdf") as pdf:
    all_tables = []
    for page in pdf.pages:
        tables = page.extract_tables()
        for table in tables:
            if table:
                df = pd.DataFrame(table[1:], columns=table[0])
                all_tables.append(df)

# 合并所有表格
if all_tables:
    combined_df = pd.concat(all_tables, ignore_index=True)
    combined_df.to_excel("extracted_tables.xlsx", index=False)
```

#### 创建新 PDF

```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

c = canvas.Canvas("hello.pdf", pagesize=letter)
width, height = letter

# 添加文本
c.drawString(100, height - 100, "你好，世界！")
c.drawString(100, height - 120, "这是使用 reportlab 创建的 PDF")

# 保存
c.save()
```

#### 对扫描的 PDF 进行 OCR

```python
# 需要安装: pip install pytesseract pdf2image
import pytesseract
from pdf2image import convert_from_path

# 将 PDF 转换为图片
images = convert_from_path('scanned.pdf')

# 对每一页进行 OCR
text = ""
for i, image in enumerate(images):
    text += f"第 {i+1} 页:\n"
    text += pytesseract.image_to_string(image)
    text += "\n\n"

print(text)
```

### 填写 PDF 表单

填写 PDF 表单需要按照以下步骤操作：

1. **检查表单类型**：运行 `python scripts/check_fillable_fields <file.pdf>` 检查 PDF 是否有可填写的表单字段
2. **提取表单信息**：
   - 如果有可填写字段：运行 `python scripts/extract_form_field_info.py <input.pdf> <field_info.json>`
   - 如果没有可填写字段：运行 `python scripts/extract_form_structure.py <input.pdf> form_structure.json`
3. **创建字段值文件**：根据提取的信息创建 `field_values.json` 或 `fields.json`
4. **填写表单**：
   - 可填写字段：`python scripts/fill_fillable_fields.py <input pdf> <field_values.json> <output pdf>`
   - 不可填写字段：`python scripts/fill_pdf_form_with_annotations.py <input.pdf> fields.json <output.pdf>`

详细的表单填写说明请参考 [forms.md](./forms.md)。

## 命令行工具

### pdftotext（文本提取）

```bash
# 提取文本
pdftotext input.pdf output.txt

# 保留布局提取文本
pdftotext -layout input.pdf output.txt

# 提取特定页面
pdftotext -f 1 -l 5 input.pdf output.txt  # 第 1-5 页
```

### qpdf（高级操作）

```bash
# 合并 PDF
qpdf --empty --pages file1.pdf file2.pdf -- merged.pdf

# 拆分页面
qpdf input.pdf --pages . 1-5 -- pages1-5.pdf

# 旋转页面
qpdf input.pdf output.pdf --rotate=+90:1  # 将第 1 页旋转 90 度

# 移除密码
qpdf --password=mypassword --decrypt encrypted.pdf decrypted.pdf
```

### pdfimages（图片提取）

```bash
# 提取所有图片
pdfimages -j input.pdf output_prefix

# 这将提取所有图片为 output_prefix-000.jpg, output_prefix-001.jpg 等
```

## 配置说明

### Python 依赖

根据需要安装以下库：

```bash
# 基础 PDF 操作
pip install pypdf

# 文本和表格提取
pip install pdfplumber

# 创建 PDF
pip install reportlab

# OCR 识别
pip install pytesseract pdf2image

# 高级渲染
pip install pypdfium2
```

### 系统依赖

某些功能需要安装系统工具：

```bash
# macOS
brew install poppler qpdf imagemagick tesseract

# Ubuntu/Debian
sudo apt-get install poppler-utils qpdf imagemagick tesseract-ocr
```

## 示例

### 示例 1：批量处理 PDF

```python
import os
import glob
from pypdf import PdfReader, PdfWriter

def batch_merge_pdfs(input_dir, output_file):
    writer = PdfWriter()
    pdf_files = sorted(glob.glob(os.path.join(input_dir, "*.pdf")))
    
    for pdf_file in pdf_files:
        reader = PdfReader(pdf_file)
        for page in reader.pages:
            writer.add_page(page)
        print(f"已处理: {pdf_file}")
    
    with open(output_file, "wb") as output:
        writer.write(output)
    print(f"合并完成: {output_file}")

batch_merge_pdfs("./pdfs", "merged.pdf")
```

### 示例 2：添加水印

```python
from pypdf import PdfReader, PdfWriter

# 创建或加载水印
watermark = PdfReader("watermark.pdf").pages[0]

# 应用到所有页面
reader = PdfReader("document.pdf")
writer = PdfWriter()

for page in reader.pages:
    page.merge_page(watermark)
    writer.add_page(page)

with open("watermarked.pdf", "wb") as output:
    writer.write(output)
```

### 示例 3：密码保护

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("input.pdf")
writer = PdfWriter()

for page in reader.pages:
    writer.add_page(page)

# 添加密码
writer.encrypt("userpassword", "ownerpassword")

with open("encrypted.pdf", "wb") as output:
    writer.write(output)
```

## 快速参考

| 任务 | 最佳工具 | 命令/代码 |
|------|-----------|--------------|
| 合并 PDF | pypdf | `writer.add_page(page)` |
| 拆分 PDF | pypdf | 每页一个文件 |
| 提取文本 | pdfplumber | `page.extract_text()` |
| 提取表格 | pdfplumber | `page.extract_tables()` |
| 创建 PDF | reportlab | Canvas 或 Platypus |
| 命令行合并 | qpdf | `qpdf --empty --pages ...` |
| OCR 扫描 PDF | pytesseract | 先转换为图片 |
| 填写 PDF 表单 | pdf-lib 或 pypdf | 参见 forms.md |

## 常见问题

### Q: 如何处理加密的 PDF？
A: 使用 `qpdf --password=<密码> --decrypt encrypted.pdf decrypted.pdf` 或在 Python 中使用 `reader.decrypt("密码")`。

### Q: OCR 识别不准确怎么办？
A: 可以尝试：
1. 提高图片分辨率（使用 `convert_from_path(dpi=300)`）
2. 预处理图片（调整对比度、去噪）
3. 使用特定语言的 OCR 模型

### Q: 如何处理中文 PDF？
A: 对于中文 PDF：
1. 使用支持中文的 OCR 引擎（如 `tesseract chi_sim`）
2. 在创建 PDF 时使用支持中文的字体
3. 使用 `pdfplumber` 提取文本时，确保正确编码

### Q: ReportLab 中的上下标显示为黑框怎么办？
A: 不要使用 Unicode 上下标字符（₀₁₂₃₄₅₆₇₈₉, ⁰¹²³⁴⁵⁶⁷⁸⁹）。应使用 ReportLab 的 XML 标记：
```python
# 下标
Paragraph("H<sub>2</sub>O", styles['Normal'])
# 上标
Paragraph("x<super>2</super>", styles['Normal'])
```

## 相关文档

- [SKILL.md](./SKILL.md) - 英文技能定义和详细指南
- [forms.md](./forms.md) - PDF 表单填写详细说明
- [reference.md](./reference.md) - 高级功能和更多示例

## 许可证

本技能使用专有许可证，完整的许可条款请参见 [LICENSE.txt](./LICENSE.txt)。

## 下一步

- 查看 [forms.md](./forms.md) 了解如何填写 PDF 表单
- 查看 [reference.md](./reference.md) 了解高级功能和 JavaScript 库
- 探索 scripts/ 目录中的实用脚本
