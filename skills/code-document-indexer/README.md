# Code Document Indexer

> **English** | [中文](./README.zh-CN.md)

Automatically generate file header comments and maintain CODE_INDEX.md documentation index for any project type.

## Features

- 🤖 **Auto-detect** project type and technology stack
- 📝 **Multi-language support** (Vue, React, Python, Go, Java, Rust, etc.)
- 📊 **Generate index** - Create CODE_INDEX.md at project root
- 🔄 **Keep sync** - Update docs when code changes
- 🎯 **Smart analysis** - Extract functionality from code content

## Commands

### 1. Initialize Documentation System
```
/document-init
```
Scan entire project, add header comments to all code files, create CODE_INDEX.md index.

**What it does:**
1. Auto-detect project structure and technology stack
2. Scan common source directories
3. Generate header comments for each file
4. Generate CODE_INDEX.md at project root
5. Update project_rules.md with documentation standards

### 2. Update Index Document
```
/document-update
```
Update CODE_INDEX.md index only, without modifying file headers.

### 3. Add Comment to Single File
```
/document-file <file-path>
```
Add header comment to specified file.

**Examples:**
```
/document-file /src/components/UserForm.vue
/document-file /backend/api/users.py
/document-file /lib/utils/helpers.js
```

### 4. Check Documentation Completeness
```
/document-check
```
Check which files are missing header comments.

## Supported Languages

### Web Frontend
- Vue, React, Angular, Svelte
- JavaScript, TypeScript
- CSS, SCSS, Less, Stylus

### Backend
- Python, Java, Kotlin
- Go, Rust, Ruby
- PHP, C#, C/C++

### Mobile
- Swift (iOS)
- Kotlin (Android)
- Dart (Flutter)

### Config & Docs
- YAML, JSON, XML, TOML
- Markdown, reStructuredText

## File Header Examples

### Vue/React Components
```vue
<!--
  File Path: /src/components/UserForm.vue
  Description: User registration form component
  Main Features:
    - Form validation
    - API integration
    - Error handling
-->
```

### JavaScript/TypeScript
```javascript
/**
 * File Path: /src/api/users.js
 * Description: User management API client
 * Main Features:
 *   - User CRUD operations
 *   - Authentication
 */
```

### Python
```python
"""
File Path: /backend/api/users.py
Description: User management API routes
Main Features:
    - User CRUD operations
    - Authentication endpoints
"""
```

### Go
```go
// File Path: /internal/service/user.go
// Description: User service implementation
// Main Features:
//   - User CRUD
//   - Authentication
```

### Java
```java
/**
 * File Path: /src/main/java/com/example/UserService.java
 * Description: User business logic service
 * Main Features:
 *   - User registration
 *   - Password management
 */
```

## Workflow

**After generating or modifying code:**

1. **New Files:**
   - Add header comment at file beginning
   - Update CODE_INDEX.md

2. **Modified Files:**
   - Update header comment if functionality changes
   - Update CODE_INDEX.md if description changes

3. **Deleted Files:**
   - Remove entry from CODE_INDEX.md

**Quick Actions:**
- Batch update: `/document-update`
- Check missing: `/document-check`

## CODE_INDEX.md Structure

```markdown
# Project Code Index

Auto-generated documentation index.

**Last Updated**: 2024-XX-XX

## Overview

| Category | Count |
|----------|-------|
| Total Files | XX |
| Documented | XX |
| Missing Docs | XX |

## Directory Structure

### src/components/
- **UserForm.vue** - User registration form
- **DataTable.vue** - Data table component

### src/api/
- **users.js** - User management API
- **auth.js** - Authentication API

## File Statistics by Type

| Type | Count | Documented |
|------|-------|------------|
| Vue Components | X | X |
| JavaScript | X | X |
| Python | X | X |
```

## Auto-Detection

The skill automatically detects:

**Project Type:**
- `package.json` → Node.js
- `requirements.txt` → Python
- `Cargo.toml` → Rust
- `go.mod` → Go
- `pom.xml` → Java
- `Gemfile` → Ruby
- `composer.json` → PHP

**Source Directories:**
- `src/`, `lib/`, `app/` - Main source
- `components/`, `pages/`, `views/` - UI
- `api/`, `services/` - API clients
- `utils/`, `helpers/` - Utilities
- `models/`, `entities/` - Data models

**Excluded Directories:**
- `node_modules/`, `.git/`, `venv/`
- `dist/`, `build/`, `target/`, `vendor/`
- Patterns from `.gitignore`

## Example Usage by Project Type

### React Project
```
User: "Initialize project docs"
→ Execute /document-init
→ Scans src/components/, src/pages/, creates CODE_INDEX.md

User: "/document-file src/hooks/useAuth.ts"
→ Adds TypeScript-style header comment
```

### Python Project
```
User: "Update docs"
→ Execute /document-update
→ Updates CODE_INDEX.md with new modules

User: "/document-check"
→ Lists undocumented files in tests/
```

### Go Project
```
User: "Document new service"
→ Execute /document-file internal/service/order.go
→ Adds Go-style package comment
```

## Best Practices

1. **Run `/document-init`** when starting a new project
2. **Run `/document-update`** after adding/removing files
3. **Run `/document-check`** periodically to find gaps
4. **Keep descriptions concise** but informative
5. **Update comments** when functionality changes

## Important Notes

- Always preserve existing comments when updating
- Use appropriate comment style for each language
- CODE_INDEX.md should be at project root
- Respect .gitignore patterns when scanning

## License

MIT
