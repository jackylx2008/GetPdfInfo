# GetPdfInfo

一个强大的 PDF 元素提取与关联分析工具，用于从矢量化 PDF 文件中提取特定元素，保存到数据库，并分析元素之间的关联性。

## 项目简介

GetPdfInfo 是一个专业的 PDF 数据提取和分析工具，能够：
- 从矢量化 PDF 文件中精确提取文本、线条、矩形等元素
- 获取每个元素的详细特征（坐标、尺寸、颜色、字体等）
- 将提取的数据保存为结构化的 CSV 数据库
- 交叉分析元素之间的空间关系和颜色关联
- 生成关联性分析报告

## 功能特性

### 1. PDF 元素提取

从矢量化 PDF 文件中提取以下元素及其特征：

#### 文本元素
- **位置信息**：左上角坐标 (x0, y0)、右下角坐标 (x1, y1)
- **尺寸信息**：宽度 (width)、高度 (height)
- **内容信息**：字符串内容 (text)
- **样式信息**：字体名称 (fontname)、字号 (size)
- **颜色信息**：描边颜色 (stroking_color)、填充颜色 (non_stroking_color)

#### 图形元素
- **线条 (Lines)**：起点、终点、线宽、颜色
- **矩形 (Rectangles)**：位置、尺寸、边框和填充颜色

#### 页面信息
- 所有元素都包含所在页码信息

### 2. CSV 数据库存储

将提取的元素数据保存为标准 CSV 格式，支持：
- **结构化存储**：统一的字段格式，便于后续处理
- **批量导出**：一次性导出所有页面的所有元素
- **追加模式**：支持向现有 CSV 文件追加新数据
- **数据加载**：从 CSV 文件重新加载数据进行分析

**CSV 数据格式：**
```csv
page,type,text,x0,y0,x1,y1,width,height,fontname,size,stroking_color,non_stroking_color
1,text,Hello,100.5,200.3,150.2,220.1,49.7,19.8,Arial,12.0,0,0,0,0,0,0
1,line,line_0,50.0,100.0,200.0,100.0,150.0,0.0,,,1,0,0,
```

### 3. 数据关联分析

提供多维度的数据关联性分析：

#### 空间关系分析
- **距离计算**：计算元素中心点之间的欧氏距离
- **重叠检测**：识别相互重叠的元素
- **对齐检测**：检测左对齐、右对齐、顶对齐、底对齐、水平居中对齐、垂直居中对齐
- **邻近关系**：根据距离阈值建立元素间的邻近关系

#### 颜色关系分析
- **颜色分组**：按照相同颜色对元素进行分组
- **颜色统计**：统计每种颜色的元素数量
- **跨页分析**：识别跨页面使用的相同颜色

### 4. 关联数据库生成

分析结果保存为新的 CSV 数据库：

- **空间关系数据库** (`*_spatial.csv`)：包含元素对的距离、重叠状态、对齐关系
- **颜色关系数据库** (`*_color.csv`)：包含颜色分组、元素计数、分布页面

## 技术架构

### 核心模块

```
GetPdfInfo/
├── main.py              # 主程序入口，命令行接口
├── pdf_parser.py        # PDF 解析模块
├── csv_database.py      # CSV 数据库模块
├── data_analyzer.py     # 数据关联分析模块
├── logging_config.py    # 日志配置模块
├── config.yaml          # 配置文件
├── requirements.txt     # 依赖列表
├── input/               # 输入文件目录
├── output/              # 输出文件目录
└── logs/                # 日志文件目录
```

### 依赖库

- **pdfplumber**：PDF 解析和元素提取
- **PyYAML**：配置文件解析
- **Python 标准库**：csv, logging, pathlib, argparse 等

## 安装指南

### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆或下载项目**
```bash
git clone https://github.com/jackylx2008/GetPdfInfo.git
cd GetPdfInfo
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **验证安装**
```bash
python main.py --help
```

## 使用指南

### 基本用法

#### 1. 解析 PDF 文件

从 PDF 文件中提取元素并保存到 CSV：

```bash
python main.py parse input/sample.pdf
```

**可选参数：**
- `-o, --output`：指定输出文件路径（默认：`./output/elements.csv`）
- `--text`：提取文本元素（默认启用）
- `--lines`：提取线条元素（默认启用）
- `--rects`：提取矩形元素（默认启用）

**示例：**
```bash
# 解析 PDF 并保存到指定文件
python main.py parse input/document.pdf -o output/my_elements.csv

# 只提取文本元素
python main.py parse input/document.pdf --text
```

#### 2. 分析数据关联性

对已提取的元素数据进行关联性分析：

```bash
python main.py analyze output/elements.csv
```

**可选参数：**
- `-o, --output`：指定输出文件路径（默认：`./output/relationships.csv`）
- `--spatial`：进行空间关系分析（默认启用）
- `--color`：进行颜色关系分析（默认启用）
- `--max-distance`：空间关系最大距离阈值（默认：100.0）
- `--page`：仅分析指定页面（默认：所有页面）

**示例：**
```bash
# 分析所有关系
python main.py analyze output/elements.csv -o output/my_relationships.csv

# 只分析第一页，最大距离 50 像素
python main.py analyze output/elements.csv --page 1 --max-distance 50.0

# 只进行颜色分析
python main.py analyze output/elements.csv --color
```

### 完整工作流程

```bash
# 步骤 1: 将 PDF 文件放入 input 目录
cp /path/to/your/document.pdf input/

# 步骤 2: 提取 PDF 元素
python main.py parse input/document.pdf -o output/doc_elements.csv

# 步骤 3: 分析元素关联性
python main.py analyze output/doc_elements.csv -o output/doc_relations.csv

# 步骤 4: 查看结果
# - output/doc_elements.csv：所有元素数据
# - output/doc_relations_spatial.csv：空间关系数据
# - output/doc_relations_color.csv：颜色关系数据
```

## 配置说明

编辑 `config.yaml` 文件可以自定义默认配置：

```yaml
# 日志配置
log_level: INFO  # 日志级别: DEBUG, INFO, WARNING, ERROR, CRITICAL
log_file: ./logs/app.log

# PDF 解析配置
pdf:
  extract_text: true
  extract_lines: true
  extract_rects: true

# 数据分析配置
analysis:
  max_distance: 100.0  # 空间关系最大距离阈值（像素）
  alignment_tolerance: 5.0  # 对齐容差（像素）

# 路径配置
paths:
  input_dir: ./input
  output_dir: ./output
```

## 输出说明

### 元素数据文件 (`elements.csv`)

包含从 PDF 提取的所有元素信息：

| 字段               | 说明           | 示例             |
| ------------------ | -------------- | ---------------- |
| page               | 页码           | 1                |
| type               | 元素类型       | text, line, rect |
| text               | 文本内容或标识 | Hello, line_0    |
| x0, y0             | 左上角坐标     | 100.5, 200.3     |
| x1, y1             | 右下角坐标     | 150.2, 220.1     |
| width              | 宽度           | 49.7             |
| height             | 高度           | 19.8             |
| fontname           | 字体名称       | Arial            |
| size               | 字号           | 12.0             |
| stroking_color     | 描边颜色       | 0,0,0            |
| non_stroking_color | 填充颜色       | 0,0,0            |

### 空间关系文件 (`*_spatial.csv`)

包含元素间的空间关系信息：

| 字段                   | 说明               |
| ---------------------- | ------------------ |
| element1_*, element2_* | 两个关联元素的信息 |
| distance               | 元素中心点距离     |
| is_overlapping         | 是否重叠           |
| left_aligned           | 是否左对齐         |
| right_aligned          | 是否右对齐         |
| top_aligned            | 是否顶对齐         |
| bottom_aligned         | 是否底对齐         |
| h_center_aligned       | 是否水平居中对齐   |
| v_center_aligned       | 是否垂直居中对齐   |

### 颜色关系文件 (`*_color.csv`)

包含颜色分组和统计信息：

| 字段               | 说明             |
| ------------------ | ---------------- |
| stroking_color     | 描边颜色         |
| non_stroking_color | 填充颜色         |
| element_count      | 该颜色的元素数量 |
| pages              | 出现的页面列表   |
| types              | 包含的元素类型   |

## 应用场景

1. **PDF 文档结构分析**：分析文档的布局和格式结构
2. **数据提取自动化**：批量提取 PDF 表格、标题、段落等
3. **版式质量检查**：检查文档的对齐、间距是否符合规范
4. **内容关联发现**：发现相关联的文本、图形元素
5. **文档比对**：通过元素特征比对不同版本的文档差异
6. **智能分类**：根据元素特征对 PDF 文档进行自动分类

## 开发指南

### 模块说明

#### PDFParser (pdf_parser.py)
- 核心类：`PDFParser`
- 主要方法：
  - `parse_all_pages()`：解析所有页面
  - `extract_text_elements()`：提取文本元素
  - `extract_line_elements()`：提取线条元素
  - `extract_rect_elements()`：提取矩形元素

#### CSVDatabase (csv_database.py)
- 核心类：`CSVDatabase`
- 主要方法：
  - `save_to_csv()`：保存数据到 CSV
  - `load_from_csv()`：从 CSV 加载数据
  - `append_to_csv()`：追加数据到 CSV

#### DataAnalyzer (data_analyzer.py)
- 核心类：`DataAnalyzer`
- 主要方法：
  - `analyze_spatial_relationships()`：分析空间关系
  - `analyze_color_relationships()`：分析颜色关系
  - `calculate_distance()`：计算元素距离
  - `check_overlap()`：检查元素重叠
  - `check_alignment()`：检查元素对齐

### 扩展开发

可以通过以下方式扩展功能：

1. **添加新的元素类型**：在 `PDFParser` 中添加新的提取方法
2. **自定义分析算法**：在 `DataAnalyzer` 中实现新的关联分析方法
3. **支持其他格式**：修改 `CSVDatabase` 支持 JSON、Excel 等格式
4. **批处理功能**：在 `main.py` 中添加批量处理多个文件的命令

## 故障排除

### 常见问题

**Q: 提示 "无法打开 PDF 文件"**
- A: 确认 PDF 文件路径正确，文件未损坏，且有读取权限

**Q: 提取的元素数量为 0**
- A: 可能是扫描版 PDF（非矢量化），本工具仅支持矢量化 PDF

**Q: 分析结果为空**
- A: 检查 `--max-distance` 参数是否过小，或元素数据是否正确加载

**Q: 内存占用过高**
- A: 大型 PDF 文件可能占用较多内存，建议分页处理或增加系统内存

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 联系方式

- 项目主页：[https://github.com/jackylx2008/GetPdfInfo](https://github.com/jackylx2008/GetPdfInfo)
- 问题反馈：[Issues](https://github.com/jackylx2008/GetPdfInfo/issues)

## 更新日志

### Version 1.0.0 (2025-11-15)
- ✨ 初始版本发布
- ✅ 实现 PDF 元素提取功能（pdf_parser.py）
- ✅ 实现 CSV 数据库存储（csv_database.py）
- ✅ 实现空间关系和颜色关系分析（data_analyzer.py）
- ✅ 提供命令行接口（main.py）
- ✅ 完整的文档和配置支持
- ✅ 修复日志格式问题（使用 lazy % formatting）
- ✅ **pdf_parser.py 已通过人工测试**（使用 test.pdf，成功提取 68,459 个元素）
