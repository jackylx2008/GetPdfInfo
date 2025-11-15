"""
PDF 解析模块。

提供从矢量化 PDF 文件中提取元素特征的功能。
"""

import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
import pdfplumber
from pdfplumber.page import Page


class PDFParser:
    """PDF 解析器类，用于提取 PDF 中的各种元素特征。"""

    def __init__(self, pdf_path: str, logger: Optional[logging.Logger] = None):
        """
        初始化 PDF 解析器。

        :param pdf_path: PDF 文件路径
        :param logger: 日志记录器，如果为 None 则使用默认记录器
        """
        self.pdf_path = Path(pdf_path)
        self.logger = logger or logging.getLogger(__name__)
        self.pdf = None
        self.elements_data: List[Dict[str, Any]] = []

    def __enter__(self):
        """上下文管理器入口。"""
        self.open()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器退出。"""
        self.close()

    def open(self):
        """打开 PDF 文件。"""
        try:
            self.pdf = pdfplumber.open(self.pdf_path)
            self.logger.info("成功打开 PDF 文件: %s", self.pdf_path)
        except Exception as e:
            self.logger.error("打开 PDF 文件失败: %s", e)
            raise

    def close(self):
        """关闭 PDF 文件。"""
        if self.pdf:
            self.pdf.close()
            self.logger.info("PDF 文件已关闭")

    def extract_text_elements(self, page: Page, page_num: int) -> List[Dict[str, Any]]:
        """
        从页面中提取文本元素及其特征。

        :param page: pdfplumber 页面对象
        :param page_num: 页码
        :return: 文本元素列表
        """
        text_elements = []

        try:
            # 提取字符级别的信息
            chars = page.chars
            for char in chars:
                element = {
                    "page": page_num,
                    "type": "text",
                    "text": char.get("text", ""),
                    "x0": round(char.get("x0", 0), 2),
                    "y0": round(char.get("y0", 0), 2),
                    "x1": round(char.get("x1", 0), 2),
                    "y1": round(char.get("y1", 0), 2),
                    "width": round(char.get("width", 0), 2),
                    "height": round(char.get("height", 0), 2),
                    "fontname": char.get("fontname", ""),
                    "size": round(char.get("size", 0), 2),
                    "stroking_color": self._color_to_string(char.get("stroking_color")),
                    "non_stroking_color": self._color_to_string(
                        char.get("non_stroking_color")
                    ),
                }
                text_elements.append(element)

            self.logger.debug(
                "页面 %d 提取了 %d 个字符元素", page_num, len(text_elements)
            )
        except Exception as e:
            self.logger.error("提取页面 %d 文本元素时出错: %s", page_num, e)

        return text_elements

    def extract_line_elements(self, page: Page, page_num: int) -> List[Dict[str, Any]]:
        """
        从页面中提取线条元素及其特征。

        :param page: pdfplumber 页面对象
        :param page_num: 页码
        :return: 线条元素列表
        """
        line_elements = []

        try:
            lines = page.lines
            for idx, line in enumerate(lines):
                element = {
                    "page": page_num,
                    "type": "line",
                    "text": f"line_{idx}",
                    "x0": round(line.get("x0", 0), 2),
                    "y0": round(line.get("y0", 0), 2),
                    "x1": round(line.get("x1", 0), 2),
                    "y1": round(line.get("y1", 0), 2),
                    "width": round(line.get("width", 0), 2),
                    "height": round(line.get("height", 0), 2),
                    "fontname": "",
                    "size": 0,
                    "stroking_color": self._color_to_string(line.get("stroking_color")),
                    "non_stroking_color": self._color_to_string(
                        line.get("non_stroking_color")
                    ),
                }
                line_elements.append(element)

            self.logger.debug(
                "页面 %d 提取了 %d 个线条元素", page_num, len(line_elements)
            )
        except Exception as e:
            self.logger.error("提取页面 %d 线条元素时出错: %s", page_num, e)

        return line_elements

    def extract_rect_elements(self, page: Page, page_num: int) -> List[Dict[str, Any]]:
        """
        从页面中提取矩形元素及其特征。

        :param page: pdfplumber 页面对象
        :param page_num: 页码
        :return: 矩形元素列表
        """
        rect_elements = []

        try:
            rects = page.rects
            for idx, rect in enumerate(rects):
                element = {
                    "page": page_num,
                    "type": "rect",
                    "text": f"rect_{idx}",
                    "x0": round(rect.get("x0", 0), 2),
                    "y0": round(rect.get("y0", 0), 2),
                    "x1": round(rect.get("x1", 0), 2),
                    "y1": round(rect.get("y1", 0), 2),
                    "width": round(rect.get("width", 0), 2),
                    "height": round(rect.get("height", 0), 2),
                    "fontname": "",
                    "size": 0,
                    "stroking_color": self._color_to_string(rect.get("stroking_color")),
                    "non_stroking_color": self._color_to_string(
                        rect.get("non_stroking_color")
                    ),
                }
                rect_elements.append(element)

            self.logger.debug(
                "页面 %d 提取了 %d 个矩形元素", page_num, len(rect_elements)
            )
        except Exception as e:
            self.logger.error("提取页面 %d 矩形元素时出错: %s", page_num, e)

        return rect_elements

    def _color_to_string(self, color: Any) -> str:
        """
        将颜色值转换为字符串。

        :param color: 颜色值（可能是元组、列表或其他格式）
        :return: 颜色的字符串表示
        """
        if color is None:
            return ""
        if isinstance(color, (tuple, list)):
            return ",".join(str(c) for c in color)
        return str(color)

    def parse_all_pages(
        self,
        extract_text: bool = True,
        extract_lines: bool = True,
        extract_rects: bool = True,
    ) -> List[Dict[str, Any]]:
        """
        解析 PDF 所有页面，提取指定类型的元素。

        :param extract_text: 是否提取文本元素
        :param extract_lines: 是否提取线条元素
        :param extract_rects: 是否提取矩形元素
        :return: 所有元素的列表
        """
        if not self.pdf:
            raise RuntimeError("PDF 文件未打开，请先调用 open() 方法")

        self.elements_data = []

        for page_num, page in enumerate(self.pdf.pages, start=1):
            self.logger.info("正在处理第 %d/%d 页", page_num, len(self.pdf.pages))

            if extract_text:
                self.elements_data.extend(self.extract_text_elements(page, page_num))

            if extract_lines:
                self.elements_data.extend(self.extract_line_elements(page, page_num))

            if extract_rects:
                self.elements_data.extend(self.extract_rect_elements(page, page_num))

        self.logger.info("PDF 解析完成，共提取 %d 个元素", len(self.elements_data))
        return self.elements_data

    def get_elements_data(self) -> List[Dict[str, Any]]:
        """
        获取已提取的元素数据。

        :return: 元素数据列表
        """
        return self.elements_data


if __name__ == "__main__":
    # 测试代码
    from logging_config import setup_logger

    logger = setup_logger(log_level=logging.INFO)

    # 示例用法
    pdf_file = "./input/test.pdf"

    try:
        with PDFParser(pdf_file, logger) as parser:
            elements = parser.parse_all_pages()
            logger.info("成功提取 %d 个元素", len(elements))

            # 显示前 5 个元素
            for i, elem in enumerate(elements[:5]):
                logger.info("元素 %d: %s", i + 1, elem)

            # 统计元素类型
            type_counts = {}
            for elem in elements:
                elem_type = elem["type"]
                type_counts[elem_type] = type_counts.get(elem_type, 0) + 1

            logger.info("\n元素类型统计:")
            for elem_type, count in type_counts.items():
                logger.info("  %s: %d 个", elem_type, count)

    except FileNotFoundError:
        logger.warning("示例 PDF 文件不存在: %s", pdf_file)
        logger.info("请将 PDF 文件放入 input 目录后重试")
