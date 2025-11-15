# GetPdfInfo 项目结构

```
GetPdfInfo/
│
├── main.py                  # 主程序入口，提供命令行接口
├── pdf_parser.py            # PDF 解析模块，提取元素特征
├── csv_database.py          # CSV 数据库模块，数据存储和读取
├── data_analyzer.py         # 数据分析模块，关联性分析
├── logging_config.py        # 日志配置模块
├── quick_start.py           # 快速入门示例脚本
│
├── config.yaml              # 配置文件
├── requirements.txt         # Python 依赖列表
│
├── README.md                # 项目说明文档（主文档）
├── TUTORIAL.md              # 使用教程
├── LICENSE                  # 许可证文件
├── .gitignore               # Git 忽略配置
│
├── input/                   # 输入文件目录（PDF 文件存放处）
├── output/                  # 输出文件目录（CSV 结果存放处）
└── logs/                    # 日志文件目录（自动创建）
```

## 核心模块说明

### 1. main.py - 主程序
- **功能**：命令行接口，整合所有功能
- **命令**：
  - `parse` - 解析 PDF 文件
  - `analyze` - 分析数据关联性
- **使用**：`python main.py <command> [options]`

### 2. pdf_parser.py - PDF 解析器
- **类**：`PDFParser`
- **功能**：
  - 打开和读取 PDF 文件
  - 提取文本元素（字符级别）
  - 提取线条元素
  - 提取矩形元素
- **特性**：支持上下文管理器

### 3. csv_database.py - CSV 数据库
- **类**：`CSVDatabase`
- **功能**：
  - 保存数据到 CSV 文件
  - 从 CSV 文件加载数据
  - 追加数据到现有文件
- **字段**：标准化的 13 个字段

### 4. data_analyzer.py - 数据分析器
- **类**：`DataAnalyzer`
- **功能**：
  - 计算元素间距离
  - 检测元素重叠
  - 检查元素对齐关系
  - 空间关系分析
  - 颜色关系分析

### 5. logging_config.py - 日志配置
- **函数**：`setup_logger()`
- **功能**：
  - 配置日志记录器
  - 同时输出到控制台和文件
  - 可自定义日志级别

## 配置文件

### config.yaml
包含所有默认配置：
- 日志配置（级别、文件路径）
- PDF 解析选项
- 分析参数（距离阈值、容差）
- 路径配置

## 文档文件

### README.md
主要文档，包含：
- 项目介绍
- 完整功能说明
- 安装和使用指南
- API 文档
- 应用场景

### TUTORIAL.md
使用教程，包含：
- 快速开始步骤
- 示例命令
- 常见问题解决
- 实用技巧

## 数据流程

```
PDF 文件 (input/)
    ↓
[pdf_parser.py] 解析提取元素
    ↓
元素数据 (List[Dict])
    ↓
[csv_database.py] 保存到 CSV
    ↓
elements.csv (output/)
    ↓
[csv_database.py] 加载数据
    ↓
[data_analyzer.py] 关联分析
    ↓
关系数据 (List[Dict])
    ↓
[csv_database.py] 保存结果
    ↓
relationships_spatial.csv (output/)
relationships_color.csv (output/)
```

## 目录说明

### input/
- 存放待处理的 PDF 文件
- 该目录在 .gitignore 中，不会提交到版本控制

### output/
- 存放生成的 CSV 数据文件
- 该目录在 .gitignore 中，不会提交到版本控制

### logs/
- 存放日志文件
- 程序运行时自动创建
- 日志文件名在 config.yaml 中配置

## 扩展开发

### 添加新的元素类型
在 `pdf_parser.py` 中添加新的提取方法，如：
```python
def extract_image_elements(self, page, page_num):
    # 实现图像元素提取
    pass
```

### 添加新的分析算法
在 `data_analyzer.py` 中添加新的分析方法，如：
```python
def analyze_text_patterns(self):
    # 实现文本模式分析
    pass
```

### 支持其他输出格式
扩展 `csv_database.py`，添加 JSON、Excel 等格式支持

### 添加新命令
在 `main.py` 中添加新的子解析器和命令处理函数

## 依赖说明

### 核心依赖
- **pdfplumber** (>=0.10.0)
  - 用途：PDF 解析和元素提取
  - 自动依赖：Pillow, pdfminer.six 等

- **PyYAML** (>=6.0)
  - 用途：配置文件解析

### Python 标准库
- csv - CSV 文件处理
- logging - 日志记录
- pathlib - 路径操作
- argparse - 命令行参数解析
- math - 数学计算

## 版本信息

当前版本：1.0.0
发布日期：2025-11-15
Python 要求：>= 3.8

## 维护和更新

查看项目更新：
```bash
git pull origin main
```

更新依赖：
```bash
pip install -r requirements.txt --upgrade
```
