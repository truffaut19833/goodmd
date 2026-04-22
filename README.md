# Markdown文档排版工具

一个遵循Anthropic风格的Markdown文档格式化工具，用于改善Markdown文档的排版和可读性。

## 功能特性

- **标题规范化**：统一标题格式，确保`#`号后有一个空格
- **列表格式化**：标准化列表缩进和间距
- **代码块处理**：确保代码块前后有空行
- **链接规范化**：修复链接格式中的常见问题
- **段落优化**：统一段落间距，避免连续空行
- **文件编码**：支持UTF-8编码

## Anthropic风格指南

本工具遵循的Anthropic风格原则：

1. **一致性**：所有标题、列表、代码块格式统一
2. **可读性**：适当的空行和间距提高阅读体验
3. **简洁性**：避免冗余格式和多余的空格
4. **标准化**：遵循通用的Markdown最佳实践

## 安装使用

### 要求
- Python 3.6+

### 基本使用

```bash
# 格式化单个文件（原地修改）
python md_formatter.py document.md

# 格式化并输出到新文件
python md_formatter.py input.md output.md

# 格式化当前目录所有markdown文件
python md_formatter.py *.md
```

### 选项说明

```
-h, --help            显示帮助信息
-o, --output FILE     输出文件（仅处理单个文件时有效）
-c, --check           检查文件是否需要格式化，不实际修改
```

### 检查模式

```bash
# 检查文件是否需要格式化
python md_formatter.py --check document.md

# 检查多个文件
python md_formatter.py --check *.md
```

## 示例

### 格式化前

```markdown
#标题1
这是一个段落。

-列表项1
-  列表项2

[链接] (https://example.com)
```

### 格式化后

```markdown
# 标题1

这是一个段落。

- 列表项1
- 列表项2

[链接](https://example.com)
```

## 集成使用

### 在Python代码中使用

```python
from md_formatter import MarkdownFormatter

formatter = MarkdownFormatter()
with open('document.md', 'r', encoding='utf-8') as f:
    content = f.read()

formatted_content = formatter.format(content)

with open('document_formatted.md', 'w', encoding='utf-8') as f:
    f.write(formatted_content)
```

### 预提交钩子（Git Hook）

可以将工具集成到Git预提交钩子中，确保所有Markdown文件都符合格式规范：

```bash
# .git/hooks/pre-commit
#!/bin/bash
python md_formatter.py --check *.md
if [ $? -ne 0 ]; then
    echo "请运行 'python md_formatter.py *.md' 格式化Markdown文件"
    exit 1
fi
```

## 开发说明

### 项目结构

```
.
├── md_formatter.py    # 主程序
├── README.md          # 说明文档
└── requirements.txt   # 依赖列表（可选）
```

### 扩展自定义规则

可以通过继承`MarkdownFormatter`类并添加新的规则方法来扩展功能：

```python
class CustomFormatter(MarkdownFormatter):
    def __init__(self):
        super().__init__()
        # 添加自定义规则
        self.rules.append(self._custom_rule)

    def _custom_rule(self, lines):
        # 实现自定义格式化逻辑
        return lines
```

## 许可证

MIT License