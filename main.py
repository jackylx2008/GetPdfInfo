"""
GetPdfInfo 主程序。

提供命令行接口，用于解析 PDF 文件、保存数据和分析关联性。
"""

import argparse
import logging
from pathlib import Path
import yaml
from logging_config import setup_logger
from pdf_parser import PDFParser
from csv_database import CSVDatabase
from data_analyzer import DataAnalyzer


def load_config(config_path: str = "./config.yaml") -> dict:
    """
    加载配置文件。

    :param config_path: 配置文件路径
    :return: 配置字典
    """
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f) or {}
        return config
    except FileNotFoundError:
        return {}


def parse_pdf_command(args, app_logger):
    """
    执行 PDF 解析命令。

    :param args: 命令行参数
    :param app_logger: 日志记录器
    """
    app_logger.info("开始解析 PDF 文件: %s", args.input)

    # 解析 PDF
    with PDFParser(args.input, app_logger) as parser:
        elements = parser.parse_all_pages(
            extract_text=args.text, extract_lines=args.lines, extract_rects=args.rects
        )

    # 保存到 CSV
    if elements:
        db = CSVDatabase(app_logger)
        db.save_to_csv(elements, args.output)
        app_logger.info("PDF 解析完成，结果已保存到: %s", args.output)
    else:
        app_logger.warning("未提取到任何元素")


def analyze_command(args, app_logger):
    """
    执行数据分析命令。

    :param args: 命令行参数
    :param app_logger: 日志记录器
    """
    app_logger.info("开始分析数据关联性: %s", args.input)

    # 加载数据
    db = CSVDatabase(app_logger)
    data = db.load_from_csv(args.input)

    if not data:
        app_logger.error("无法加载数据或数据为空")
        return

    # 分析关联性
    analyzer = DataAnalyzer(app_logger)
    analyzer.load_data(data)

    # 空间关系分析
    if args.spatial:
        relationships = analyzer.analyze_spatial_relationships(
            max_distance=args.max_distance, page_filter=args.page
        )

        if relationships:
            spatial_output = args.output.replace(".csv", "_spatial.csv")
            # 保存空间关系
            spatial_fieldnames = [
                "element1_page",
                "element1_type",
                "element1_text",
                "element1_x0",
                "element1_y0",
                "element2_page",
                "element2_type",
                "element2_text",
                "element2_x0",
                "element2_y0",
                "distance",
                "is_overlapping",
                "left_aligned",
                "right_aligned",
                "top_aligned",
                "bottom_aligned",
                "h_center_aligned",
                "v_center_aligned",
            ]

            # 创建自定义保存方法
            import csv

            with open(spatial_output, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=spatial_fieldnames)
                writer.writeheader()
                writer.writerows(relationships)

            app_logger.info("空间关系已保存到: %s", spatial_output)

    # 颜色关系分析
    if args.color:
        color_rels = analyzer.analyze_color_relationships(page_filter=args.page)

        if color_rels:
            color_output = args.output.replace(".csv", "_color.csv")

            import csv

            color_fieldnames = [
                "stroking_color",
                "non_stroking_color",
                "element_count",
                "pages",
                "types",
            ]

            with open(color_output, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=color_fieldnames)
                writer.writeheader()
                for rel in color_rels:
                    rel["pages"] = str(rel["pages"])
                    rel["types"] = str(rel["types"])
                    writer.writerow(rel)

            app_logger.info("颜色关系已保存到: %s", color_output)


def main():
    """主函数。"""
    # 加载配置
    config = load_config()

    # 设置日志
    log_level = getattr(logging, config.get("log_level", "INFO").upper(), logging.INFO)
    log_file = config.get("log_file", "./logs/app.log")
    app_logger = setup_logger(log_level=log_level, log_file=log_file)

    # 创建参数解析器
    parser = argparse.ArgumentParser(
        description="GetPdfInfo - PDF 元素提取与关联分析工具"
    )
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # parse 命令
    parse_parser = subparsers.add_parser("parse", help="解析 PDF 文件")
    parse_parser.add_argument("input", help="输入 PDF 文件路径")
    parse_parser.add_argument(
        "-o",
        "--output",
        default="./output/elements.csv",
        help="输出 CSV 文件路径 (默认: ./output/elements.csv)",
    )
    parse_parser.add_argument(
        "--text", action="store_true", default=True, help="提取文本元素 (默认: True)"
    )
    parse_parser.add_argument(
        "--lines", action="store_true", default=True, help="提取线条元素 (默认: True)"
    )
    parse_parser.add_argument(
        "--rects", action="store_true", default=True, help="提取矩形元素 (默认: True)"
    )

    # analyze 命令
    analyze_parser = subparsers.add_parser("analyze", help="分析数据关联性")
    analyze_parser.add_argument("input", help="输入 CSV 数据文件路径")
    analyze_parser.add_argument(
        "-o",
        "--output",
        default="./output/relationships.csv",
        help="输出关系文件路径 (默认: ./output/relationships.csv)",
    )
    analyze_parser.add_argument(
        "--spatial", action="store_true", default=True, help="分析空间关系 (默认: True)"
    )
    analyze_parser.add_argument(
        "--color", action="store_true", default=True, help="分析颜色关系 (默认: True)"
    )
    analyze_parser.add_argument(
        "--max-distance",
        type=float,
        default=100.0,
        help="空间关系最大距离阈值 (默认: 100.0)",
    )
    analyze_parser.add_argument(
        "--page", type=int, default=None, help="仅分析指定页面 (默认: 所有页面)"
    )

    # 解析参数
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # 执行命令
    try:
        if args.command == "parse":
            parse_pdf_command(args, app_logger)
        elif args.command == "analyze":
            analyze_command(args, app_logger)
    except Exception as e:
        app_logger.error("执行命令时出错: %s", str(e), exc_info=True)


if __name__ == "__main__":
    main()
