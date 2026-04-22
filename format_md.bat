@echo off
REM Markdown文档格式化工具 - Windows批处理脚本
REM 用法: format_md.bat [文件或模式]

if "%1"=="" (
    echo 用法: format_md.bat ^<文件.md^> [输出文件.md]
    echo        format_md.bat *.md
    echo.
    echo 选项:
    echo   -c, --check  检查格式，不修改
    echo   -h, --help   显示帮助
    exit /b 1
)

python md_formatter.py %*