"""
CSV 数据库模块。

提供将 PDF 元素数据保存到 CSV 文件的功能。
"""

import csv
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional


class CSVDatabase:
    """CSV 数据库类，用于保存和读取 PDF 元素数据。"""

    # 定义 CSV 文件的列名
    FIELDNAMES = [
        "page",
        "type",
        "text",
        "x0",
        "y0",
        "x1",
        "y1",
        "width",
        "height",
        "fontname",
        "size",
        "stroking_color",
        "non_stroking_color",
    ]

    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        初始化 CSV 数据库。

        :param logger: 日志记录器，如果为 None 则使用默认记录器
        """
        self.logger = logger or logging.getLogger(__name__)

    def save_to_csv(
        self, data: List[Dict[str, Any]], output_path: str, mode: str = "w"
    ) -> bool:
        """
        将数据保存到 CSV 文件。

        :param data: 要保存的数据列表
        :param output_path: 输出文件路径
        :param mode: 文件打开模式 ('w' 为覆盖, 'a' 为追加)
        :return: 是否成功保存
        """
        try:
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            with open(output_file, mode, newline="", encoding="utf-8") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.FIELDNAMES)

                # 如果是写入模式或文件为空，写入表头
                if mode == "w" or output_file.stat().st_size == 0:
                    writer.writeheader()

                # 写入数据
                for row in data:
                    # 确保只写入定义的字段
                    filtered_row = {k: row.get(k, "") for k in self.FIELDNAMES}
                    writer.writerow(filtered_row)

            self.logger.info("成功保存 %d 条记录到 %s", len(data), output_path)
            return True

        except Exception as e:
            self.logger.error("保存 CSV 文件时出错: %s", e)
            return False

    def load_from_csv(self, input_path: str) -> List[Dict[str, Any]]:
        """
        从 CSV 文件加载数据。

        :param input_path: 输入文件路径
        :return: 数据列表
        """
        data = []

        try:
            with open(input_path, "r", newline="", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)

                for row in reader:
                    # 转换数值类型
                    processed_row = self._process_row(row)
                    data.append(processed_row)

            self.logger.info("成功从 %s 加载 %d 条记录", input_path, len(data))
            return data

        except FileNotFoundError:
            self.logger.error("文件不存在: %s", input_path)
            return []
        except Exception as e:
            self.logger.error("加载 CSV 文件时出错: %s", e)
            return []

    def _process_row(self, row: Dict[str, str]) -> Dict[str, Any]:
        """
        处理 CSV 行数据，转换数据类型。

        :param row: CSV 行数据
        :return: 处理后的数据
        """
        processed = {}

        for key, value in row.items():
            if key == "page":
                processed[key] = int(value) if value else 0
            elif key in ["x0", "y0", "x1", "y1", "width", "height", "size"]:
                processed[key] = float(value) if value else 0.0
            else:
                processed[key] = value

        return processed

    def append_to_csv(self, data: List[Dict[str, Any]], output_path: str) -> bool:
        """
        追加数据到 CSV 文件。

        :param data: 要追加的数据列表
        :param output_path: 输出文件路径
        :return: 是否成功追加
        """
        return self.save_to_csv(data, output_path, mode="a")


if __name__ == "__main__":
    # 测试代码
    from logging_config import setup_logger

    logger = setup_logger(log_level=logging.INFO)
    db = CSVDatabase(logger)

    # 测试数据
    test_data = [
        {
            "page": 1,
            "type": "text",
            "text": "Hello",
            "x0": 100.5,
            "y0": 200.3,
            "x1": 150.2,
            "y1": 220.1,
            "width": 49.7,
            "height": 19.8,
            "fontname": "Arial",
            "size": 12.0,
            "stroking_color": "0,0,0",
            "non_stroking_color": "0,0,0",
        },
        {
            "page": 1,
            "type": "line",
            "text": "line_0",
            "x0": 50.0,
            "y0": 100.0,
            "x1": 200.0,
            "y1": 100.0,
            "width": 150.0,
            "height": 0.0,
            "fontname": "",
            "size": 0.0,
            "stroking_color": "0,0,0",
            "non_stroking_color": "",
        },
    ]

    # 保存测试
    output_file = "./output/test_elements.csv"
    db.save_to_csv(test_data, output_file)

    # 加载测试
    loaded_data = db.load_from_csv(output_file)
    logger.info("加载的数据: %s", loaded_data)
