# Skills-ZH

> [English](./README.md) | **中文**

Skills-ZH 是基于 Anthropic 官方 Skills 仓库的中文社区项目，专注于为中文用户提供本地化的技能文档和自定义技能。

## 项目概述

本项目旨在为中文用户提供更好的 Claude Skills 使用体验，通过：

- 🌐 **文档汉化**：为官方技能提供中文文档
- 🎯 **自定义技能**：开发适合中文用户的原创技能
- 📚 **使用指南**：提供详细的中文使用说明
- 🔧 **工具支持**：开发辅助工具提升开发效率

## 汉化策略

### 核心原则

**只汉化文档，不汉化技能本身**

我们选择只汉化 README 文档，而不修改 SKILL.md 文件，原因如下：

1. **Claude 读取的是英文**：SKILL.md 是给 Claude AI 读取的指令，保持英文可以确保最佳兼容性
2. **技术术语准确性**：很多技术术语在英文中更准确
3. **维护成本**：官方更新时，如果汉化了 SKILL.md，每次都要重新翻译
4. **功能不受影响**：SKILL.md 的内容不会影响用户使用体验

### 汉化范围

- ✅ **README.md** → **README-zh.md**（主要文档）
- ✅ **参考文档** → **reference-zh.md**（技术指南）
- ✅ **使用示例** → **examples-zh.md**（示例文件）
- ❌ **SKILL.md**（保持原样，不修改）
- ❌ **代码文件**（保持原样，不修改）

## 技能分类

### 官方技能（已汉化）

以下技能已提供中文文档：

#### 文档处理技能
- **[markdown-to-excel](./skills/markdown-to-excel/README-zh.md)** - Markdown 表格转 Excel 工具
- **[code-document-indexer](./skills/code-document-indexer/README-zh.md)** - 代码文档索引器
- **[pdf](./skills/pdf/)** - PDF 处理技能
- **[docx](./skills/docx/)** - Word 文档处理技能
- **[pptx](./skills/pptx/)** - PowerPoint 处理技能
- **[xlsx](./skills/xlsx/)** - Excel 处理技能

#### 开发工具
- **[skill-creator](./skills/skill-creator/)** - 技能创建工具
- **[mcp-builder](./skills/mcp-builder/)** - MCP 服务器构建器
- **[webapp-testing](./skills/webapp-testing/)** - Web 应用测试

#### 创意设计
- **[algorithmic-art](./skills/algorithmic-art/)** - 算法艺术生成
- **[canvas-design](./skills/canvas-design/)** - Canvas 设计工具
- **[theme-factory](./skills/theme-factory/)** - 主题工厂
- **[slack-gif-creator](./skills/slack-gif-creator/)** - Slack GIF 创建器

#### 企业应用
- **[brand-guidelines](./skills/brand-guidelines/)** - 品牌指南
- **[internal-comms](./skills/internal-comms/)** - 内部沟通
- **[doc-coauthoring](./skills/doc-coauthoring/)** - 文档协作
- **[frontend-design](./skills/frontend-design/)** - 前端设计

#### API 集成
- **[claude-api](./skills/claude-api/)** - Claude API 集成指南

### 自定义技能

- **[chinese-novelist-skill](./skills/chinese-novelist-skill/)** - 中文小说创作技能（完全汉化）

## 快速开始

### 安装技能

#### Claude Code

```bash
# 注册为 Claude Code 插件
/plugin marketplace add <你的GitHub用户名>/skills-zh

# 安装技能
/plugin install document-skills@<你的用户名>-skills-zh
/plugin install example-skills@<你的用户名>-skills-zh
```

#### Claude.ai

1. 在 Claude.ai 中选择项目设置
2. 上传技能文件夹或压缩包
3. 技能即可使用

### 使用技能

在 Claude 中直接提及技能名称即可激活：

```
用户: "使用 markdown-to-excel 技能将这个表格转换为 Excel"
用户: "使用 pdf 技能提取表单字段"
用户: "使用 code-document-indexer 为项目生成文档索引"
```

## 项目结构

```
skills-zh/
├── skills/                    # 技能目录
│   ├── [官方技能]/          # 来自官方仓库
│   │   ├── SKILL.md        # 技能定义（英文，不修改）
│   │   ├── README.md       # 英文文档
│   │   └── README-zh.md   # 中文文档
│   └── [自定义技能]/       # 我们开发的技能
├── spec/                    # 技能规范
├── template/                # 技能模板
├── PROJECT_GUIDE-zh.md     # 项目规范文档
├── CHANGELOG-zh.md         # 更新日志
└── README-zh.md           # 本文档
```

## 贡献指南

我们欢迎各种形式的贡献！

### 贡献类型

1. **汉化贡献**：翻译技能文档
2. **技能贡献**：开发新技能
3. **文档贡献**：完善项目文档
4. **Bug 修复**：修复现有问题

### 贡献流程

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 汉化规范

请参考 [PROJECT_GUIDE-zh.md](./PROJECT_GUIDE-zh.md) 了解详细的汉化规范和质量标准。

## 同步官方更新

当官方仓库有更新时，我们会及时同步：

```bash
# 1. 克隆官方仓库
git clone https://github.com/anthropics/skills.git /tmp/skills-official

# 2. 复制新技能
cp -r /tmp/skills-official/skills/new-skill skills/

# 3. 创建中文文档
# 手动翻译 README.md → README-zh.md

# 4. 提交更新
git add skills/new-skill/
git commit -m "chore: 同步官方新技能"
git push origin main
```

## 版本管理

本项目遵循语义化版本控制（Semantic Versioning）。

查看 [CHANGELOG-zh.md](./CHANGELOG-zh.md) 了解详细的版本历史。

## 许可证

- **官方技能**：保持原许可证（Apache 2.0 或其他）
- **自定义技能**：使用 MIT 许可证
- **文档**：使用 MIT 许可证

## 注意事项

1. **不要修改官方技能的 SKILL.md**
2. **保持代码文件的原样**
3. **及时同步官方更新**
4. **维护文档的时效性**
5. **尊重原作者的版权**

## 参考资源

- [官方 Skills 仓库](https://github.com/anthropics/skills)
- [Agent Skills 规范](http://agentskills.io)
- [Claude 支持文档](https://support.claude.com)
- [项目规范文档](./PROJECT_GUIDE-zh.md)

## 联系方式

如有问题或建议，欢迎：
- 提交 Issue
- 创建 Pull Request
- 参与讨论

---

**Skills-ZH** - 让 Claude Skills 更好地服务中文用户 🇨🇳
