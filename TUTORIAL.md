# GetPdfInfo 使用教程

本教程将引导您快速上手 GetPdfInfo 工具。

## 准备工作

### 1. 安装依赖

```powershell
pip install -r requirements.txt
```

### 2. 准备 PDF 文件

将您要分析的 PDF 文件放入 `input` 目录：

```powershell
# 创建 input 目录（如果不存在）
mkdir input

# 复制您的 PDF 文件到 input 目录
cp C:\your\path\document.pdf input\
```

## 使用方法

### 方法一：使用命令行工具（推荐）

#### 步骤 1：解析 PDF 文件

```powershell
python main.py parse input\document.pdf
```

这将：
- 提取 PDF 中的所有文本、线条、矩形元素
- 保存到 `output\elements.csv`

#### 步骤 2：分析数据关联性

```powershell
python main.py analyze output\elements.csv
```

这将生成：
- `output\relationships_spatial.csv` - 空间关系数据
- `output\relationships_color.csv` - 颜色关系数据

### 方法二：使用快速入门脚本

```powershell
# 1. 准备一个名为 sample.pdf 的文件放入 input 目录
cp input\your_file.pdf input\sample.pdf

# 2. 运行快速入门脚本
python quick_start.py
```

### 方法三：在代码中使用

```python
from logging_config import setup_logger
from pdf_parser import PDFParser
from csv_database import CSVDatabase
from data_analyzer import DataAnalyzer

# 设置日志
logger = setup_logger()

# 解析 PDF
with PDFParser("input/your_file.pdf", logger) as parser:
    elements = parser.parse_all_pages()

# 保存到 CSV
db = CSVDatabase(logger)
db.save_to_csv(elements, "output/my_data.csv")

# 分析关联性
analyzer = DataAnalyzer(logger)
analyzer.load_data(elements)
relationships = analyzer.analyze_spatial_relationships()
```

## 高级用法

### 自定义输出路径

```powershell
python main.py parse input\doc.pdf -o output\custom_name.csv
```

### 只提取特定元素类型

```python
# 只提取文本
with PDFParser("input/file.pdf", logger) as parser:
    elements = parser.parse_all_pages(
        extract_text=True,
        extract_lines=False,
        extract_rects=False
    )
```

### 分析特定页面

```powershell
python main.py analyze output\elements.csv --page 1
```

### 调整距离阈值

```powershell
python main.py analyze output\elements.csv --max-distance 50.0
```

## 查看结果

### 使用 Excel 打开 CSV 文件

```powershell
# 在 Excel 中打开
start excel output\elements.csv
```

### 使用 PowerShell 查看数据

```powershell
# 查看前 10 行
Get-Content output\elements.csv | Select-Object -First 10

# 导入并查看
Import-Csv output\elements.csv | Format-Table
```

## 常见问题

### 问题：提示找不到模块

**解决方案：**
```powershell
pip install -r requirements.txt
```

### 问题：无法打开 PDF 文件

**检查：**
1. 文件路径是否正确
2. 文件是否为矢量 PDF（非扫描版）
3. 文件是否有读取权限

### 问题：提取的元素为空

**原因：**
- 可能是扫描版 PDF，本工具仅支持矢量 PDF

**验证方法：**
在 PDF 阅读器中尝试选择文本，如果能选中则是矢量 PDF

## 下一步

- 查看 [README.md](README.md) 了解完整功能
- 查看 [config.yaml](config.yaml) 自定义配置
- 查看源代码了解实现细节

## 技巧和建议

1. **大文件处理**：对于大型 PDF，建议使用 `--page` 参数分页处理
2. **数据分析**：可以将导出的 CSV 导入 Excel、Python pandas 等工具进行深入分析
3. **批量处理**：可以编写脚本循环处理多个 PDF 文件
4. **自定义分析**：基于 `data_analyzer.py` 开发自己的分析算法

## 示例：批量处理多个文件

```powershell
# 处理 input 目录下所有 PDF 文件
Get-ChildItem input\*.pdf | ForEach-Object {
    $basename = $_.BaseName
    python main.py parse $_.FullName -o "output\${basename}_elements.csv"
    python main.py analyze "output\${basename}_elements.csv" -o "output\${basename}_relations.csv"
}
```

祝您使用愉快！
