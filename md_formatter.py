#!/usr/bin/env python3
"""
Markdown文档排版工具 - Anthropic风格
格式化markdown文档，使其符合Anthropic的文档风格标准。
"""

import re
import sys
import argparse
from pathlib import Path
from typing import List, Tuple, Optional


class MarkdownFormatter:
    """Markdown文档格式化器，遵循Anthropic风格指南"""

    def __init__(self):
        self.rules = [
            self._normalize_headings,
            self._normalize_lists,
            self._normalize_code_blocks,
            self._normalize_links,
            self._normalize_paragraphs,
            self._ensure_trailing_newline,
        ]

    def format(self, content: str) -> str:
        """格式化markdown内容"""
        lines = content.split('\n')

        for rule in self.rules:
            lines = rule(lines)

        return '\n'.join(lines)

    def _normalize_headings(self, lines: List[str]) -> List[str]:
        """规范化标题格式"""
        result = []
        for line in lines:
            # 确保标题后有空格
            match = re.match(r'^(#{1,6})\s*(.+)$', line)
            if match:
                hashes, text = match.groups()
                # 移除文本前后的空格
                text = text.strip()
                # 确保#号和文本之间有一个空格
                line = f"{hashes} {text}"
            result.append(line)
        return result

    def _normalize_lists(self, lines: List[str]) -> List[str]:
        """规范化列表格式"""
        result = []
        in_list = False
        prev_line_was_list = False

        for i, line in enumerate(lines):
            stripped = line.lstrip()

            # 检测列表项
            is_list_item = False
            prefix = ""
            content = ""

            # 检查无序列表：*或-开头
            # 匹配格式：-项目、- 项目、- 等
            unordered_match = re.match(r'^([*-])\s*(.*)$', stripped)
            if unordered_match:
                prefix_char, potential_content = unordered_match.groups()
                # 排除格式标记：**粗体**、*斜体*、--破折号
                if potential_content == '':
                    # 只有标记，没有内容，可能是列表标记
                    is_list_item = True
                    prefix = prefix_char
                    content = ''
                elif not (prefix_char == '*' and potential_content.startswith('*')) and \
                     not (prefix_char == '-' and potential_content.startswith('-')):
                    # 有内容，且不是格式标记
                    is_list_item = True
                    prefix = prefix_char
                    content = potential_content

            # 检查有序列表：数字加点开头
            ordered_match = re.match(r'^(\d+\.)\s*(.*)$', stripped)
            if ordered_match:
                is_list_item = True
                prefix, content = ordered_match.groups()

            if is_list_item:
                # 确保列表标记后有一个空格
                content = content.strip()
                indent = len(line) - len(stripped)

                # 标准化缩进：确保是2的倍数
                if indent % 2 != 0 and indent > 0:
                    indent -= 1

                # 如果是列表开始，确保前面有空行
                if not in_list and i > 0 and lines[i-1].strip() != '':
                    result.append('')

                in_list = True
                prev_line_was_list = True
                line = ' ' * indent + f"{prefix} {content}"
            else:
                # 不是列表项
                if in_list and stripped == '':
                    # 空行结束列表
                    in_list = False
                elif in_list and not stripped.startswith((' ', '\t')) and stripped != '':
                    # 非缩进行且非空行，结束列表
                    in_list = False
                    # 确保列表后有空行
                    result.append(line)
                    result.append('')
                    continue

                prev_line_was_list = False

            result.append(line)

        return result

    def _normalize_code_blocks(self, lines: List[str]) -> List[str]:
        """规范化代码块格式"""
        result = []
        in_code_block = False
        code_block_indent = 0

        for i, line in enumerate(lines):
            stripped = line.lstrip()

            # 检测代码块开始/结束
            if stripped.startswith('```'):
                if not in_code_block:
                    # 代码块开始前确保有空行
                    if i > 0 and lines[i-1].strip() != '':
                        result.append('')
                    in_code_block = True
                else:
                    in_code_block = False
                    # 代码块结束后确保有空行
                    if i < len(lines) - 1 and lines[i+1].strip() != '':
                        result.append(line)
                        result.append('')
                        continue

            result.append(line)

        return result

    def _normalize_links(self, lines: List[str]) -> List[str]:
        """规范化链接格式"""
        result = []

        for line in lines:
            # 修复常见的链接格式问题
            # 1. 处理 [文本] (URL) 格式，移除括号前的空格
            line = re.sub(r'\[([^\]]+)\]\s+\(([^)]+)\)', r'[\1](\2)', line)
            # 2. 移除链接URL内部的多余空格
            line = re.sub(r'\[([^\]]+)\]\(\s*([^)]+)\s*\)', r'[\1](\2)', line)
            # 3. 确保引用链接格式正确
            line = re.sub(r'\[([^\]]+)\]:\s+(\S+)', r'[\1]: \2', line)
            result.append(line)

        return result

    def _normalize_paragraphs(self, lines: List[str]) -> List[str]:
        """规范化段落格式"""
        result = []
        in_paragraph = False

        for line in lines:
            stripped = line.strip()

            if stripped == '':
                # 空行：段落结束
                if in_paragraph:
                    result.append(line)
                    in_paragraph = False
                # 避免多个连续空行
                if not result or result[-1].strip() != '':
                    result.append(line)
            else:
                # 非空行
                if not in_paragraph and result and result[-1].strip() != '':
                    # 新段落开始，确保前面有一个空行
                    result.append('')
                in_paragraph = True
                result.append(line)

        return result

    def _ensure_trailing_newline(self, lines: List[str]) -> List[str]:
        """确保文件以换行符结尾"""
        if lines and lines[-1].strip() != '':
            lines.append('')
        return lines


def format_file(input_path: Path, output_path: Optional[Path] = None) -> None:
    """格式化markdown文件"""
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        print(f"错误: 无法读取文件 {input_path}，请确保是UTF-8编码")
        return

    formatter = MarkdownFormatter()
    formatted_content = formatter.format(content)

    if output_path is None:
        output_path = input_path

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(formatted_content)

    print(f"已格式化: {input_path} -> {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Markdown文档排版工具 - Anthropic风格',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s document.md           # 格式化单个文件（原地修改）
  %(prog)s input.md output.md    # 格式化并输出到新文件
  %(prog)s *.md                  # 格式化所有markdown文件
        """
    )

    parser.add_argument(
        'files',
        nargs='+',
        help='要格式化的markdown文件'
    )

    parser.add_argument(
        '-o', '--output',
        help='输出文件（仅当处理单个文件时有效）'
    )

    parser.add_argument(
        '-c', '--check',
        action='store_true',
        help='检查文件是否需要格式化，不实际修改'
    )

    args = parser.parse_args()

    if len(args.files) > 1 and args.output:
        print("错误: 处理多个文件时不能使用--output选项")
        sys.exit(1)

    formatter = MarkdownFormatter()

    for file_path in args.files:
        path = Path(file_path)

        if not path.exists():
            print(f"警告: 文件不存在 {path}")
            continue

        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            print(f"错误: 无法读取文件 {path}，请确保是UTF-8编码")
            continue

        formatted_content = formatter.format(content)

        if args.check:
            if content != formatted_content:
                print(f"需要格式化: {path}")
                sys.exit(1)
            else:
                print(f"格式正确: {path}")
        else:
            if len(args.files) == 1 and args.output:
                output_path = Path(args.output)
            else:
                output_path = path

            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(formatted_content)

            if output_path == path:
                print(f"已格式化: {path}")
            else:
                print(f"已格式化: {path} -> {output_path}")


if __name__ == '__main__':
    main()