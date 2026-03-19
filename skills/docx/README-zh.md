# DOCX 技能

> [English](./SKILL.md) | **中文**

## 功能概述

DOCX 技能用于创建、读取、编辑和操作 Word 文档（.docx 文件）。当用户提及"Word 文档"、".docx"，或需要生成带有专业格式的文档（如目录、标题、页码、信头）时使用此技能。也适用于从 .docx 文件提取或重组内容、插入或替换图片、执行查找替换、处理修订或批注，或将内容转换为精美的 Word 文档。

## 主要特性

- 📄 **文档创建**：使用 JavaScript 生成专业的 .docx 文档
- 🔧 **文档编辑**：通过解包和编辑 XML 来修改现有文档
- 📊 **格式支持**：支持表格、图片、页眉页脚、目录等复杂格式
- ✏️ **修订跟踪**：处理文档的修订和批注
- 🔄 **格式转换**：支持 .doc 到 .docx 的转换
- ✅ **文档验证**：验证文档是否符合规范

## 适用场景

- 创建专业报告、备忘录、信函等文档
- 编辑现有 Word 文档的内容和格式
- 从文档中提取或重组内容
- 处理文档的修订和批注
- 将其他格式内容转换为 Word 文档

## 使用方法

### 快速参考

| 任务 | 方法 |
|------|------|
| 读取/分析内容 | `pandoc` 或解包获取原始 XML |
| 创建新文档 | 使用 `docx-js`（见下方创建新文档） |
| 编辑现有文档 | 解包 → 编辑 XML → 重新打包（见下方编辑现有文档） |

### 格式转换

将旧的 `.doc` 文件转换为 `.docx`：

```bash
python scripts/office/soffice.py --headless --convert-to docx document.doc
```

### 读取内容

```bash
# 带修订跟踪的文本提取
pandoc --track-changes=all document.docx -o output.md

# 访问原始 XML
python scripts/office/unpack.py document.docx unpacked/
```

### 转换为图片

```bash
python scripts/office/soffice.py --headless --convert-to pdf document.docx
pdftoppm -jpeg -r 150 document.pdf page
```

### 接受修订

生成接受所有修订的干净文档（需要 LibreOffice）：

```bash
python scripts/accept_changes.py input.docx output.docx
```

## 创建新文档

使用 JavaScript 生成 .docx 文件，然后进行验证。安装：`npm install -g docx`

### 基本设置

```javascript
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
        Header, Footer, AlignmentType, PageOrientation, LevelFormat, ExternalHyperlink,
        InternalHyperlink, Bookmark, FootnoteReferenceRun, PositionalTab,
        PositionalTabAlignment, PositionalTabRelativeTo, PositionalTabLeader,
        TabStopType, TabStopPosition, Column, SectionType,
        TableOfContents, HeadingLevel, BorderStyle, WidthType, ShadingType,
        VerticalAlign, PageNumber, PageBreak } = require('docx');

const doc = new Document({ sections: [{ children: [/* 内容 */] }] });
Packer.toBuffer(doc).then(buffer => fs.writeFileSync("doc.docx", buffer));
```

### 验证文档

创建文件后进行验证。如果验证失败，解包、修复 XML 并重新打包。

```bash
python scripts/office/validate.py doc.docx
```

### 页面大小

```javascript
// 重要：docx-js 默认为 A4，不是 US Letter
// 始终显式设置页面大小以获得一致的结果
sections: [{
  properties: {
    page: {
      size: {
        width: 12240,   // 8.5 英寸（DXA 单位）
        height: 15840   // 11 英寸（DXA 单位）
      },
      margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } // 1 英寸边距
    }
  },
  children: [/* 内容 */]
}]
```

**常用页面大小（DXA 单位，1440 DXA = 1 英寸）：**

| 纸张 | 宽度 | 高度 | 内容宽度（1" 边距） |
|------|------|------|---------------------|
| US Letter | 12,240 | 15,840 | 9,360 |
| A4（默认） | 11,906 | 16,838 | 9,026 |

### 样式（覆盖内置标题）

使用 Arial 作为默认字体（通用支持）。标题保持黑色以提高可读性。

```javascript
const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } }, // 12pt 默认
    paragraphStyles: [
      // 重要：使用精确的 ID 来覆盖内置样式
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 32, bold: true, font: "Arial" },
        paragraph: { spacing: { before: 240, after: 240 }, outlineLevel: 0 } }, // outlineLevel 对 TOC 必需
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 28, bold: true, font: "Arial" },
        paragraph: { spacing: { before: 180, after: 180 }, outlineLevel: 1 } },
    ]
  },
  sections: [{
    children: [
      new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("标题")] }),
    ]
  }]
});
```

### 列表（不要使用 Unicode 项目符号）

```javascript
// ❌ 错误 - 不要手动插入项目符号字符
new Paragraph({ children: [new TextRun("• 项目")] })  // 错误
new Paragraph({ children: [new TextRun("\u2022 项目")] })  // 错误

// ✅ 正确 - 使用带有 LevelFormat.BULLET 的编号配置
const doc = new Document({
  numbering: {
    config: [
      { reference: "bullets",
        levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
      { reference: "numbers",
        levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    ]
  },
  sections: [{
    children: [
      new Paragraph({ numbering: { reference: "bullets", level: 0 },
        children: [new TextRun("项目符号项")] }),
      new Paragraph({ numbering: { reference: "numbers", level: 0 },
        children: [new TextRun("编号项")] }),
    ]
  }]
});
```

### 表格

```javascript
// 重要：表格需要双重宽度 - 在表格上设置 columnWidths，在每个单元格上设置 width
const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
const borders = { top: border, bottom: border, left: border, right: border };

new Table({
  width: { size: 9360, type: WidthType.DXA }, // 始终使用 DXA（百分比在 Google Docs 中会出错）
  columnWidths: [4680, 4680], // 必须等于表格宽度
  rows: [
    new TableRow({
      children: [
        new TableCell({
          borders,
          width: { size: 4680, type: WidthType.DXA }, // 也要在每个单元格上设置
          shading: { fill: "D5E8F0", type: ShadingType.CLEAR }, // 使用 CLEAR 而不是 SOLID
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          children: [new Paragraph({ children: [new TextRun("单元格")] })]
        })
      ]
    })
  ]
})
```

### 图片

```javascript
// 重要：type 参数是必需的
new Paragraph({
  children: [new ImageRun({
    type: "png", // 必需：png, jpg, jpeg, gif, bmp, svg
    data: fs.readFileSync("image.png"),
    transformation: { width: 200, height: 150 },
    altText: { title: "标题", description: "描述", name: "名称" } // 三个都必需
  })]
})
```

### 分页符

```javascript
// 重要：PageBreak 必须在 Paragraph 内
new Paragraph({ children: [new PageBreak()] })

// 或使用 pageBreakBefore
new Paragraph({ pageBreakBefore: true, children: [new TextRun("新页面")] })
```

### 超链接

```javascript
// 外部链接
new Paragraph({
  children: [new ExternalHyperlink({
    children: [new TextRun({ text: "点击这里", style: "Hyperlink" })],
    link: "https://example.com",
  })]
})

// 内部链接（书签 + 引用）
new Paragraph({ heading: HeadingLevel.HEADING_1, children: [
  new Bookmark({ id: "chapter1", children: [new TextRun("第 1 章")] }),
]})
new Paragraph({ children: [new InternalHyperlink({
  children: [new TextRun({ text: "见第 1 章", style: "Hyperlink" })],
  anchor: "chapter1",
})]})
```

## 编辑现有文档

**按顺序执行以下 3 个步骤。**

### 步骤 1：解包

```bash
python scripts/office/unpack.py document.docx unpacked/
```

提取 XML、美化打印、合并相邻的运行，并将智能引号转换为 XML 实体（`&#x201C;` 等），以便在编辑时保留它们。使用 `--merge-runs false` 跳过运行合并。

### 步骤 2：编辑 XML

编辑 `unpacked/word/` 中的文件。有关模式，请参阅下方的 XML 参考。

**使用 "Claude" 作为作者**用于修订和批注，除非用户明确要求使用不同的名称。

**直接使用 Edit 工具进行字符串替换。不要编写 Python 脚本。**

**重要：新内容使用智能引号。** 添加带有撇号或引号的文本时，使用 XML 实体生成智能引号：

```xml
<w:t>Here&#x2019;s a quote: &#x201C;Hello&#x201D;</w:t>
```

### 步骤 3：打包

```bash
python scripts/office/pack.py unpacked/ output.docx --original document.docx
```

使用自动修复验证、压缩 XML 并创建 DOCX。使用 `--validate false` 跳过验证。

## 配置说明

### 依赖项

- **pandoc**：文本提取
- **docx**：`npm install -g docx`（新文档）
- **LibreOffice**：PDF 转换（通过 `scripts/office/soffice.py` 自动配置）
- **Poppler**：用于图片的 `pdftoppm`

## 示例

### 创建带有表格的文档

```javascript
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, 
        BorderStyle, WidthType, ShadingType } = require('docx');

const doc = new Document({
  sections: [{
    children: [
      new Paragraph({ children: [new TextRun("销售报告")] }),
      new Table({
        width: { size: 9360, type: WidthType.DXA },
        columnWidths: [4680, 4680],
        rows: [
          new TableRow({
            children: [
              new TableCell({
                width: { size: 4680, type: WidthType.DXA },
                children: [new Paragraph({ children: [new TextRun("产品")] })]
              }),
              new TableCell({
                width: { size: 4680, type: WidthType.DXA },
                children: [new Paragraph({ children: [new TextRun("销售额")] })]
              })
            ]
          })
        ]
      })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => fs.writeFileSync("report.docx", buffer));
```

### 编辑文档中的文本

```bash
# 1. 解包
python scripts/office/unpack.py document.docx unpacked/

# 2. 编辑 XML（使用 Edit 工具）
# 将 "30 days" 替换为 "60 days"

# 3. 重新打包
python scripts/office/pack.py unpacked/ output.docx --original document.docx
```

## 常见问题

### Q: docx-js 默认使用什么页面大小？
A: docx-js 默认使用 A4 页面大小。如果需要 US Letter，必须显式设置为 12240 x 15840 DXA。

### Q: 如何在表格中正确设置宽度？
A: 必须在表格上设置 `width` 和 `columnWidths`，并且每个单元格也要设置 `width`。始终使用 `WidthType.DXA` 而不是 `WidthType.PERCENTAGE`。

### Q: 如何处理文档的修订？
A: 使用 `<w:ins>` 标记插入，使用 `<w:del>` 标记删除。在 `<w:del>` 内部使用 `<w:delText>` 而不是 `<w:t>`。

### Q: 如何添加批注？
A: 首先运行 `comment.py` 脚本，然后在 document.xml 中添加批注标记。批注标记是 `<w:p>` 的直接子元素，绝不能在 `<w:r>` 内部。

## 许可证

Proprietary. 详见 [LICENSE.txt](./LICENSE.txt)
