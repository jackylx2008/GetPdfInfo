"""项目验证脚本 - 检查项目完整性。"""

import os
from pathlib import Path


def check_project_structure():
    """检查项目结构完整性。"""
    print("=" * 60)
    print("GetPdfInfo 项目验证")
    print("=" * 60)

    # 必需的文件
    required_files = [
        "main.py",
        "pdf_parser.py",
        "csv_database.py",
        "data_analyzer.py",
        "logging_config.py",
        "quick_start.py",
        "config.yaml",
        "requirements.txt",
        "README.md",
        "TUTORIAL.md",
        "PROJECT_STRUCTURE.md",
    ]

    # 必需的目录
    required_dirs = ["input", "output"]

    print("\n检查必需文件:")
    all_files_ok = True
    for file in required_files:
        if Path(file).exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - 缺失")
            all_files_ok = False

    print("\n检查必需目录:")
    all_dirs_ok = True
    for directory in required_dirs:
        if Path(directory).exists():
            print(f"  ✓ {directory}/")
        else:
            print(f"  ✗ {directory}/ - 缺失")
            all_dirs_ok = False

    print("\n" + "=" * 60)
    if all_files_ok and all_dirs_ok:
        print("项目结构验证通过！")
        print("\n下一步:")
        print("  1. 安装依赖: pip install -r requirements.txt")
        print("  2. 将 PDF 文件放入 input 目录")
        print("  3. 运行: python main.py parse input/your_file.pdf")
    else:
        print("项目结构不完整，请检查缺失的文件和目录")

    print("=" * 60)


if __name__ == "__main__":
    check_project_structure()
