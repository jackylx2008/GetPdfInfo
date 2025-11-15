"""
快速入门示例。

演示如何使用 GetPdfInfo 工具的基本功能。
"""

import logging
from logging_config import setup_logger
from pdf_parser import PDFParser
from csv_database import CSVDatabase
from data_analyzer import DataAnalyzer


def quick_start_example():
    """快速入门示例函数。"""
    # 设置日志
    logger = setup_logger(log_level=logging.INFO)

    logger.info("=" * 60)
    logger.info("GetPdfInfo 快速入门示例")
    logger.info("=" * 60)

    # 1. 解析 PDF 文件
    pdf_path = "./input/sample.pdf"
    elements_csv = "./output/example_elements.csv"

    logger.info("\n步骤 1: 解析 PDF 文件")
    logger.info("PDF 文件: %s", pdf_path)

    try:
        with PDFParser(pdf_path, logger) as parser:
            elements = parser.parse_all_pages(
                extract_text=True, extract_lines=True, extract_rects=True
            )

        logger.info("成功提取 %d 个元素", len(elements))

        # 2. 保存到 CSV
        logger.info("\n步骤 2: 保存元素数据到 CSV")
        db = CSVDatabase(logger)
        db.save_to_csv(elements, elements_csv)

        # 3. 分析数据关联性
        logger.info("\n步骤 3: 分析数据关联性")
        analyzer = DataAnalyzer(logger)
        analyzer.load_data(elements)

        # 空间关系分析
        logger.info("  - 进行空间关系分析...")
        spatial_rels = analyzer.analyze_spatial_relationships(max_distance=100.0)
        logger.info("    找到 %d 个空间关系", len(spatial_rels))

        # 颜色关系分析
        logger.info("  - 进行颜色关系分析...")
        color_rels = analyzer.analyze_color_relationships()
        logger.info("    找到 %d 个颜色组", len(color_rels))

        # 4. 保存分析结果
        logger.info("\n步骤 4: 保存分析结果")

        if spatial_rels:
            import csv

            spatial_csv = "./output/example_spatial.csv"
            fieldnames = list(spatial_rels[0].keys())
            with open(spatial_csv, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(spatial_rels)
            logger.info("  - 空间关系已保存: %s", spatial_csv)

        if color_rels:
            import csv

            color_csv = "./output/example_color.csv"
            fieldnames = [
                "stroking_color",
                "non_stroking_color",
                "element_count",
                "pages",
                "types",
            ]
            with open(color_csv, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                for rel in color_rels:
                    rel["pages"] = str(rel["pages"])
                    rel["types"] = str(rel["types"])
                    writer.writerow(rel)
            logger.info("  - 颜色关系已保存: %s", color_csv)

        # 完成
        logger.info("\n" + "=" * 60)
        logger.info("快速入门示例完成！")
        logger.info("=" * 60)
        logger.info("\n生成的文件:")
        logger.info("  1. %s - 元素数据", elements_csv)
        if spatial_rels:
            logger.info("  2. %s - 空间关系", spatial_csv)
        if color_rels:
            logger.info("  3. %s - 颜色关系", color_csv)

    except FileNotFoundError:
        logger.error("\nPDF 文件不存在: %s", pdf_path)
        logger.info("\n请按照以下步骤操作:")
        logger.info("  1. 在 input 目录中放入一个 PDF 文件")
        logger.info("  2. 将文件命名为 sample.pdf")
        logger.info("  3. 重新运行此示例")
        logger.info("\n或者使用命令行工具:")
        logger.info("  python main.py parse your_file.pdf")

    except Exception as e:
        logger.error("运行示例时出错: %s", str(e), exc_info=True)


if __name__ == "__main__":
    quick_start_example()
