---
name: "code-document-indexer"
description: "Auto-generates file header comments and maintains CODE_INDEX.md documentation index for any project type. Invoke when initializing project docs, adding new files, modifying code, or when user asks to update code documentation."
---

# Code Document Indexer

## Purpose

Automatically maintain project code documentation system:
1. Add standardized header comments to each code file (file path, description, main features)
2. Create and maintain CODE_INDEX.md at project root
3. Ensure documentation stays synchronized with code changes

## When to Invoke

**Must invoke this skill when:**
- Initializing a new project and need to establish documentation system
- User asks to "update code index" or "refresh documentation"
- New code files added and need header comments
- Code functionality changed and need to update comments/index
- User asks "what does this file do" or "what's the project structure"

## Commands

### 1. Initialize Documentation System
```
/document-init
```
Scan entire project, add header comments to all code files, create CODE_INDEX.md index.

**Execution Steps:**
1. Auto-detect project structure and technology stack
2. Scan common source directories (src/, lib/, app/, etc.)
3. Generate header comments for each file (if not already present)
4. Generate CODE_INDEX.md at project root
5. Update/create project_rules.md with documentation standards

### 2. Update Index Document
```
/document-update
```
Update CODE_INDEX.md index only, without modifying file headers. Use after file structure changes.

**Execution Steps:**
1. Re-scan project structure
2. Update CODE_INDEX.md file list and descriptions
3. Preserve existing descriptions, add defaults for new files
4. Update statistics section

### 3. Add Comment to Single File
```
/document-file <file-path>
```
Add header comment to specified file. Use for new files.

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
Check which files are missing header comments, output missing list.

## Supported File Types & Header Formats

### Web Frontend Files

**Vue/React/Angular Components:**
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

**JavaScript/TypeScript:**
```javascript
/**
 * File Path: /src/api/users.js
 * Description: User management API client
 * Main Features:
 *   - User CRUD operations
 *   - Authentication
 */
```

**CSS/SCSS/Less:**
```css
/**
 * File Path: /src/styles/components.css
 * Description: Component styles
 * Main Features:
 *   - Button styles
 *   - Form layouts
 */
```

### Backend Files

**Python:**
```python
"""
File Path: /backend/api/users.py
Description: User management API routes
Main Features:
    - User CRUD operations
    - Authentication endpoints
"""
```

**Java/Kotlin:**
```java
/**
 * File Path: /src/main/java/com/example/UserService.java
 * Description: User business logic service
 * Main Features:
 *   - User registration
 *   - Password management
 */
```

**Go:**
```go
// File Path: /internal/service/user.go
// Description: User service implementation
// Main Features:
//   - User CRUD
//   - Authentication
```

**Ruby:**
```ruby
# File Path: /app/models/user.rb
# Description: User model
# Main Features:
#   - Validations
#   - Associations
```

**PHP:**
```php
<?php
/**
 * File Path: /src/Controllers/UserController.php
 * Description: User management controller
 * Main Features:
 *   - User CRUD
 *   - Authentication
 */
```

**C/C++:**
```cpp
/**
 * File Path: /src/core/engine.cpp
 * Description: Game engine core
 * Main Features:
 *   - Rendering
 *   - Physics simulation
 */
```

**C#:**
```csharp
/// <summary>
/// File Path: /Services/UserService.cs
/// Description: User management service
/// Main Features:
///   - User CRUD
///   - Authentication
/// </summary>
```

**Rust:**
```rust
//! File Path: /src/auth/mod.rs
//! Description: Authentication module
//! Main Features:
//!   - JWT handling
//!   - Password hashing
```

### Mobile Files

**Swift:**
```swift
//
//  File Path: /iOS/Views/UserProfileView.swift
//  Description: User profile view controller
//  Main Features:
//    - Profile display
//    - Edit functionality
//
```

**Kotlin (Android):**
```kotlin
/**
 * File Path: /app/src/main/java/com/example/UserActivity.kt
 * Description: User profile activity
 * Main Features:
 *   - Profile display
 *   - Edit functionality
 */
```

### Config & Other Files

**YAML/JSON/XML:**
```yaml
# File Path: /config/database.yml
# Description: Database configuration
# Main Features:
#   - Connection settings
#   - Pool configuration
```

**Markdown:**
```markdown
<!--
  File Path: /docs/api.md
  Description: API documentation
  Main Features:
    - Endpoint reference
    - Examples
-->
```

## Auto-Detection Rules

The skill automatically detects project structure:

### Common Source Directories
- `src/` - Main source code
- `lib/` - Library code
- `app/` - Application code
- `components/` - UI components
- `pages/` / `views/` - Page components
- `api/` / `services/` - API clients
- `utils/` / `helpers/` - Utilities
- `models/` / `entities/` - Data models
- `controllers/` / `handlers/` - Controllers
- `config/` / `settings/` - Configuration

### Common File Extensions
- **Frontend**: .vue, .jsx, .tsx, .js, .ts, .svelte
- **Backend**: .py, .java, .kt, .go, .rb, .php, .cs, .rs
- **Mobile**: .swift, .m, .mm, .dart
- **Styles**: .css, .scss, .sass, .less, .styl
- **Config**: .yml, .yaml, .json, .toml, .xml
- **Docs**: .md, .rst

## CODE_INDEX.md Structure

```markdown
# Project Code Index

Auto-generated documentation index for the project.

**Last Updated**: 2024-XX-XX

## Overview

| Category | Count |
|----------|-------|
| Total Files | XX |
| Documented | XX |
| Missing Docs | XX |

## Directory Structure

### src/components/
- **UserForm.vue** - User registration form with validation
- **DataTable.vue** - Reusable data table component

### src/api/
- **users.js** - User management API client
- **auth.js** - Authentication API

### src/utils/
- **helpers.js** - Common utility functions
- **validators.js** - Form validation rules

## File Statistics by Type

| Type | Count | Documented |
|------|-------|------------|
| Vue Components | X | X |
| JavaScript | X | X |
| Python | X | X |
| ... | ... | ... |
```

## Workflow for Code Changes

**After generating or modifying code, MUST perform:**

1. **For New Files:**
   - Add header comment at file beginning
   - Update CODE_INDEX.md with new file entry

2. **For Modified Files:**
   - Check if header comment needs update (when functionality changes)
   - Update CODE_INDEX.md if description changes

3. **For Deleted Files:**
   - Remove corresponding entry from CODE_INDEX.md

**Quick Actions:**
- Batch update: Run `/document-update` to sync all changes
- Check missing: Run `/document-check` to see undocumented files

## Implementation Steps

### For /document-init:

1. **Detect Project Type:**
   - Check for package.json (Node.js)
   - Check for requirements.txt/Pipfile (Python)
   - Check for Cargo.toml (Rust)
   - Check for go.mod (Go)
   - Check for pom.xml/build.gradle (Java)
   - Check for Gemfile (Ruby)
   - Check for composer.json (PHP)

2. **Scan Source Directories:**
   ```bash
   # Find all source files
   find . -type f \( \
     -name "*.vue" -o -name "*.js" -o -name "*.ts" -o -name "*.jsx" -o -name "*.tsx" \
     -o -name "*.py" -o -name "*.java" -o -name "*.kt" -o -name "*.go" -o -name "*.rs" \
     -o -name "*.rb" -o -name "*.php" -o -name "*.cs" -o -name "*.swift" \
     -o -name "*.css" -o -name "*.scss" -o -name "*.yaml" -o -name "*.yml" \
   \) -not -path "*/node_modules/*" -not -path "*/.git/*" -not -path "*/venv/*"
   ```

3. **For Each File Without Header:**
   - Read file content to understand functionality
   - Detect file type and use appropriate comment format
   - Generate header comment with path, description, features
   - Insert at file beginning

4. **Generate CODE_INDEX.md:**
   - Group files by directory
   - Extract descriptions from headers
   - Calculate statistics
   - Write to project root

5. **Update/Created project_rules.md:**
   - Add documentation standards section
   - Include command reference

### For /document-update:

1. Re-scan project structure
2. Read existing CODE_INDEX.md
3. Compare and update:
   - Add new files with default descriptions
   - Remove deleted files
   - Preserve existing descriptions
4. Update statistics

### For /document-file:

1. Read the specified file
2. Detect file type from extension
3. Analyze content for functionality
4. Generate appropriate header comment
5. Insert at file beginning

### For /document-check:

1. Scan all source files
2. Check for header comment presence
3. Categorize by:
   - Has documentation
   - Missing documentation
4. Output summary and detailed list

## Language-Specific Detection

### JavaScript/TypeScript Projects
- Look for: `export`, `import`, `function`, `class`, `component`
- Extract: Component names, function purposes, API endpoints

### Python Projects
- Look for: `def`, `class`, `import`, decorator patterns
- Extract: Class docstrings, function purposes, module descriptions

### Java/Kotlin Projects
- Look for: `class`, `interface`, `@Annotation`, `public`
- Extract: Class names, method purposes, service types

### Go Projects
- Look for: `package`, `func`, `type`, `struct`
- Extract: Package purpose, function descriptions

### Vue/React Projects
- Look for: `<template>`, `<script>`, `export default`, `props`
- Extract: Component name, props, events, functionality

## Example Usage by Project Type

### React Project
```
User: "Initialize project docs"
Action: Execute /document-init
Result: Scans src/components/, src/pages/, src/utils/, creates CODE_INDEX.md

User: "/document-file src/components/NewButton.tsx"
Result: Adds TypeScript-style header comment
```

### Python Project
```
User: "Update docs"
Action: Execute /document-update
Result: Updates CODE_INDEX.md with new modules in app/

User: "/document-check"
Result: Lists undocumented files in tests/ directory
```

### Go Project
```
User: "Document new service"
Action: Execute /document-file internal/service/order.go
Result: Adds Go-style package comment
```

## Important Notes

- Always preserve existing comments when updating
- Use appropriate comment style for each language
- Keep descriptions concise but informative
- Update CODE_INDEX.md whenever file structure changes
- CODE_INDEX.md should be at project root
- Skip: node_modules/, .git/, venv/, dist/, build/, vendor/
- Respect .gitignore patterns when scanning
