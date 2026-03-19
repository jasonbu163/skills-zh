---
name: skill-localizer
description: 专门用于将英文技能包汉化为中文版本。能够智能识别并翻译 SKILL.md 文件中的说明文本，同时保持代码、命令、文件路径等技术内容不变。适用于翻译 Claude Skills，目的是为了节省 token 消耗。
---

# 技能汉化指南

## 概述

本技能用于将英文的 Claude Skills 汉化为中文版本。主要目的是通过使用中文指令来节省 token 消耗，同时保持所有技术内容的准确性和功能完整性。

## 核心原则

### 必须翻译的内容
- **SKILL.md 前置数据（frontmatter）**：
  - `description` 字段的完整描述
  - 其他描述性字段
  
- **标题和章节**：
  - Markdown 标题（# ## ### 等）
  - 章节名称和子标题
  
- **说明文本**：
  - 概述、介绍、使用说明
  - 操作指南和工作流程说明
  - 示例说明和解释文本
  
- **注释**：
  - 代码注释（# 或 // 开头的行）
  - 文档注释（Python docstrings 等）
  - 内联注释（代码中的说明）
  
- **列表项说明**：
  - 使用指南列表
  - 注意事项和警告
  - 示例说明

### 必须保持英文的内容

- **代码内容**：
  - 函数名、类名、变量名
  - 关键字、语法结构
  - 所有代码块中的实际代码（``` ... ``` 内）
  
- **命令和路径**：
  - 命令行命令（如 `python script.py`）
  - 文件路径（如 `/path/to/file`）
  - URL 地址
  - 命令参数和选项
  
- **技术术语和标识符**：
  - `name` 字段（技能唯一标识符）
  - `license` 字段
  - API 名称、方法名
  - 配置项名称
  - XML/JSON 标签名
  
- **示例输出**：
  - 命令执行结果
  - 错误信息
  - 日志输出
  - 格式化输出示例

- **专有名词**（根据上下文判断）：
  - 品牌名称（如 "LibreOffice", "pypdf"）
  - 产品名称（如 "Claude Code", "Word"）
  - 已有中文译名的术语可选择翻译或保留英文

## 翻译工作流程

### 第一步：分析 SKILL.md 文件

1. **读取文件内容**：
   ```bash
   # 使用 read_file 工具读取完整的 SKILL.md 文件
   ```

2. **识别文件结构**：
   - 前置数据区域（--- 之间的内容）
   - 标题层级
   - 代码块位置
   - 列表和说明文本位置

3. **标记翻译区域**：
   - 确定哪些段落需要翻译
   - 标记需要保持英文的内容

### 第二步：执行翻译

#### 翻译前置数据（frontmatter）

```yaml
---
name: 保持原名  # name 字段不翻译，保持唯一标识符
description: 将英文描述翻译成中文  # description 翻译成中文
license: 保持原文  # license 不翻译
---
```

#### 翻译标题和说明

**原文：**
```markdown
## Overview

This guide covers essential PDF processing operations using Python libraries.
```

**翻译：**
```markdown
## 概述

本指南介绍了使用 Python 库进行 PDF 处理的基本操作。
```

#### 翻译代码注释

**原文：**
```python
# Read a PDF
reader = PdfReader("document.pdf")
print(f"Pages: {len(reader.pages)}")
```

**翻译：**
```python
# 读取 PDF 文件
reader = PdfReader("document.pdf")
print(f"Pages: {len(reader.pages)}")
```

#### 保持命令和代码不变

**原文：**
```bash
# Convert document to markdown with tracked changes
pandoc --track-changes=all path-to-file.docx -o output.md
```

**翻译：**
```bash
# 使用跟踪更改将文档转换为 markdown
pandoc --track-changes=all path-to-file.docx -o output.md
```

### 第三步：验证翻译质量

**检查清单：**
- [ ] 所有说明文本已翻译
- [ ] 代码内容保持英文不变
- [ ] 命令和文件路径未修改
- [ ] 技术术语翻译准确
- [ ] Markdown 格式保持完整
- [ ] 代码注释已翻译
- [ ] 前置数据正确翻译

## 特殊情况处理

### 技术术语翻译

**保留英文的术语：**
- 软件名称：`pypdf`, `reportlab`, `pdfplumber`
- API 名称：`PdfReader`, `PdfWriter`, `extract_text()`
- 编程概念：`JSON`, `XML`, `API`, `token`

**可翻译的术语：**
- `Overview` → `概述`
- `Quick Start` → `快速入门`
- `Dependencies` → `依赖项`
- `Workflow` → `工作流程`

### 代码块中的说明

代码块中的**注释应该翻译**，但**代码本身不变**：

```python
# Extract text from all pages  # 翻译
text = ""  # 保持不变（简单的赋值）
for page in reader.pages:  # 保持不变
    text += page.extract_text()  # 保持不变
```

### 命令行说明

**示例文本翻译，命令保持不变：**

```markdown
To convert a document, run:  # 翻译说明
pandoc input.docx output.md  # 保持命令不变
```

### 引用和链接

**翻译链接文本，但保留 URL：**

```markdown
See [the documentation](https://docs.claude.com) for more details.
```

**翻译：**
```markdown
详细信息请参阅[文档](https://docs.claude.com)。
```

## 完整示例

### 原文 SKILL.md

```markdown
---
name: pdf
description: Comprehensive PDF manipulation toolkit for extracting text and tables.
---

# PDF Processing Guide

## Overview

This guide covers essential PDF processing operations.

## Quick Start

```python
from pypdf import PdfReader

# Read a PDF
reader = PdfReader("document.pdf")
print(f"Pages: {len(reader.pages)}")
```

To install dependencies, run:
```bash
pip install pypdf
```
```

### 翻译后的 SKILL.md

```markdown
---
name: pdf
description: 全面的 PDF 处理工具包，用于提取文本和表格。
---

# PDF 处理指南

## 概述

本指南介绍了 PDF 处理的基本操作。

## 快速入门

```python
from pypdf import PdfReader

# 读取 PDF 文件
reader = PdfReader("document.pdf")
print(f"Pages: {len(reader.pages)}")
```

要安装依赖项，请运行：
```bash
pip install pypdf
```
```

## 翻译最佳实践

1. **保持技术准确性**：确保技术术语翻译准确，不改变原意
2. **保持一致性**：相同术语在整个文档中翻译保持一致
3. **保持可读性**：使用自然流畅的中文表达
4. **保持格式完整**：不破坏 Markdown 结构和代码格式
5. **节省 token**：这是主要目标，使用简洁的中文表达
6. **验证功能**：翻译后确保技能功能正常

## 常用翻译对照表

| 英文 | 中文 |
|------|------|
| Overview | 概述 |
| Quick Start | 快速入门 |
| Dependencies | 依赖项 |
| Workflow | 工作流程 |
| Guidelines | 指南 |
| Example | 示例 |
| Important | 重要 |
| Note | 注意 |
| Warning | 警告 |
| See also | 另请参阅 |
| Prerequisites | 先决条件 |
| Installation | 安装 |
| Usage | 用法 |
| Configuration | 配置 |

## 自动化处理建议

对于批量处理多个技能，建议按以下顺序：

1. 列出所有技能目录：`list_dir /path/to/skills`
2. 对每个技能：
   - 读取 SKILL.md 文件
   - 应用翻译规则
   - 创建新的中文版本（如 SKILL-zh.md）
3. 验证所有翻译的准确性和完整性

## 注意事项

- 永远不要翻译技能的 `name` 字段，这会破坏技能的唯一标识符
- 代码中的字符串字面量（如 "Hello World"）根据上下文决定是否翻译
- 如果不确定某个内容是否应该翻译，倾向于保持英文以避免破坏功能
- 翻译后测试技能功能是否正常工作
