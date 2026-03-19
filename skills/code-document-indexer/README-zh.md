# 代码文档索引器 (Code Document Indexer)

> [English](./README.md) | **中文**

为任何类型的项目自动生成文件头部注释并维护 CODE_INDEX.md 文档索引。

## 功能特性

- 🤖 **自动检测**项目类型和技术栈
- 📝 **多语言支持**（Vue、React、Python、Go、Java、Rust 等）
- 📊 **生成索引** - 在项目根目录创建 CODE_INDEX.md
- 🔄 **保持同步** - 代码变更时自动更新文档
- 🎯 **智能分析** - 从代码内容中提取功能描述

## 指令命令

### 1. 初始化文档系统
```
/document-init
```
扫描整个项目，为所有代码文件添加头部注释，创建 CODE_INDEX.md 索引。

**执行内容：**
1. 自动检测项目结构和技术栈
2. 扫描常见源码目录
3. 为每个文件生成头部注释
4. 在项目根目录生成 CODE_INDEX.md
5. 更新 project_rules.md 添加文档规范

### 2. 更新索引文档
```
/document-update
```
仅更新 CODE_INDEX.md 索引，不修改文件头部注释。

### 3. 为单个文件添加注释
```
/document-file <文件路径>
```
为指定文件添加头部注释。

**示例：**
```
/document-file /src/components/UserForm.vue
/document-file /backend/api/users.py
/document-file /lib/utils/helpers.js
```

### 4. 检查文档完整性
```
/document-check
```
检查哪些文件缺少头部注释。

## 支持的语言

### Web 前端
- Vue、React、Angular、Svelte
- JavaScript、TypeScript
- CSS、SCSS、Less、Stylus

### 后端
- Python、Java、Kotlin
- Go、Rust、Ruby
- PHP、C#、C/C++

### 移动端
- Swift (iOS)
- Kotlin (Android)
- Dart (Flutter)

### 配置与文档
- YAML、JSON、XML、TOML
- Markdown、reStructuredText

## 文件头部注释示例

### Vue/React 组件
```vue
<!--
  文件路径: /src/components/UserForm.vue
  功能描述: 用户注册表单组件
  主要功能:
    - 表单验证
    - API 集成
    - 错误处理
-->
```

### JavaScript/TypeScript
```javascript
/**
 * 文件路径: /src/api/users.js
 * 功能描述: 用户管理 API 客户端
 * 主要功能:
 *   - 用户增删改查操作
 *   - 身份认证
 */
```

### Python
```python
"""
文件路径: /backend/api/users.py
功能描述: 用户管理 API 路由
主要功能:
    - 用户增删改查操作
    - 认证端点
"""
```

### Go
```go
// 文件路径: /internal/service/user.go
// 功能描述: 用户服务实现
// 主要功能:
//   - 用户增删改查
//   - 身份认证
```

### Java
```java
/**
 * 文件路径: /src/main/java/com/example/UserService.java
 * 功能描述: 用户业务逻辑服务
 * 主要功能:
 *   - 用户注册
 *   - 密码管理
 */
```

## 工作流程

**生成或修改代码后，必须执行：**

1. **新增文件时：**
   - 在文件开头添加头部注释
   - 更新 CODE_INDEX.md

2. **修改现有文件时：**
   - 如功能变更，更新头部注释
   - 如描述变化，更新 CODE_INDEX.md

3. **删除文件时：**
   - 从 CODE_INDEX.md 中移除对应条目

**快捷操作：**
- 批量更新：`/document-update`
- 检查遗漏：`/document-check`

## CODE_INDEX.md 结构

```markdown
# 项目代码索引

自动生成的文档索引。

**最后更新**: 2024-XX-XX

## 概览

| 类别 | 数量 |
|------|------|
| 总文件数 | XX |
| 已文档化 | XX |
| 缺少文档 | XX |

## 目录结构

### src/components/
- **UserForm.vue** - 用户注册表单
- **DataTable.vue** - 数据表格组件

### src/api/
- **users.js** - 用户管理 API
- **auth.js** - 认证 API

## 按类型统计

| 类型 | 数量 | 已文档化 |
|------|------|----------|
| Vue 组件 | X | X |
| JavaScript | X | X |
| Python | X | X |
```

## 自动检测

技能会自动检测：

**项目类型：**
- `package.json` → Node.js
- `requirements.txt` → Python
- `Cargo.toml` → Rust
- `go.mod` → Go
- `pom.xml` → Java
- `Gemfile` → Ruby
- `composer.json` → PHP

**源码目录：**
- `src/`、`lib/`、`app/` - 主源码
- `components/`、`pages/`、`views/` - UI
- `api/`、`services/` - API 客户端
- `utils/`、`helpers/` - 工具函数
- `models/`、`entities/` - 数据模型

**排除的目录：**
- `node_modules/`、`.git/`、`venv/`
- `dist/`、`build/`、`target/`、`vendor/`
- `.gitignore` 中定义的模式

## 按项目类型的使用示例

### React 项目
```
用户: "初始化项目文档"
→ 执行 /document-init
→ 扫描 src/components/、src/pages/，创建 CODE_INDEX.md

用户: "/document-file src/hooks/useAuth.ts"
→ 添加 TypeScript 风格的头部注释
```

### Python 项目
```
用户: "更新文档"
→ 执行 /document-update
→ 更新 CODE_INDEX.md，添加新模块

用户: "/document-check"
→ 列出 tests/ 目录中缺少文档的文件
```

### Go 项目
```
用户: "为新服务添加文档"
→ 执行 /document-file internal/service/order.go
→ 添加 Go 风格的包注释
```

## 最佳实践

1. **新项目启动时**运行 `/document-init`
2. **添加/删除文件后**运行 `/document-update`
3. **定期检查**运行 `/document-check` 发现遗漏
4. **保持描述简洁**但信息完整
5. **功能变更时**更新注释

## 重要提示

- 更新时始终保留现有注释
- 为每种语言使用适当的注释风格
- CODE_INDEX.md 应位于项目根目录
- 扫描时遵循 .gitignore 模式

## 许可证

MIT
