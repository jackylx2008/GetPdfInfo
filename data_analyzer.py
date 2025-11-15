"""
数据关联分析模块。

提供交叉比对 PDF 元素数据关联性的功能。
"""

import logging
from typing import Dict, List, Any, Optional, Tuple
import math


class DataAnalyzer:
    """数据分析器类，用于分析 PDF 元素之间的关联性。"""

    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        初始化数据分析器。

        :param logger: 日志记录器，如果为 None 则使用默认记录器
        """
        self.logger = logger or logging.getLogger(__name__)
        self.elements_data: List[Dict[str, Any]] = []
        self.relationships: List[Dict[str, Any]] = []

    def load_data(self, data: List[Dict[str, Any]]):
        """
        加载要分析的元素数据。

        :param data: 元素数据列表
        """
        self.elements_data = data
        self.logger.info("已加载 %d 个元素用于分析", len(data))

    def calculate_distance(self, elem1: Dict[str, Any], elem2: Dict[str, Any]) -> float:
        """
        计算两个元素之间的距离。

        :param elem1: 第一个元素
        :param elem2: 第二个元素
        :return: 两个元素中心点之间的欧氏距离
        """
        # 计算元素中心点
        center1_x = (elem1["x0"] + elem1["x1"]) / 2
        center1_y = (elem1["y0"] + elem1["y1"]) / 2
        center2_x = (elem2["x0"] + elem2["x1"]) / 2
        center2_y = (elem2["y0"] + elem2["y1"]) / 2

        # 计算欧氏距离
        distance = math.sqrt(
            (center2_x - center1_x) ** 2 + (center2_y - center1_y) ** 2
        )
        return round(distance, 2)

    def check_overlap(self, elem1: Dict[str, Any], elem2: Dict[str, Any]) -> bool:
        """
        检查两个元素是否重叠。

        :param elem1: 第一个元素
        :param elem2: 第二个元素
        :return: 是否重叠
        """
        # 检查水平方向是否重叠
        h_overlap = not (elem1["x1"] < elem2["x0"] or elem2["x1"] < elem1["x0"])

        # 检查垂直方向是否重叠
        v_overlap = not (elem1["y1"] < elem2["y0"] or elem2["y1"] < elem1["y0"])

        return h_overlap and v_overlap

    def check_alignment(
        self, elem1: Dict[str, Any], elem2: Dict[str, Any], tolerance: float = 5.0
    ) -> Dict[str, bool]:
        """
        检查两个元素的对齐关系。

        :param elem1: 第一个元素
        :param elem2: 第二个元素
        :param tolerance: 容差范围（像素）
        :return: 包含各种对齐关系的字典
        """
        alignment = {
            "left_aligned": abs(elem1["x0"] - elem2["x0"]) < tolerance,
            "right_aligned": abs(elem1["x1"] - elem2["x1"]) < tolerance,
            "top_aligned": abs(elem1["y0"] - elem2["y0"]) < tolerance,
            "bottom_aligned": abs(elem1["y1"] - elem2["y1"]) < tolerance,
            "h_center_aligned": abs(
                (elem1["x0"] + elem1["x1"]) / 2 - (elem2["x0"] + elem2["x1"]) / 2
            )
            < tolerance,
            "v_center_aligned": abs(
                (elem1["y0"] + elem1["y1"]) / 2 - (elem2["y0"] + elem2["y1"]) / 2
            )
            < tolerance,
        }
        return alignment

    def analyze_spatial_relationships(
        self, max_distance: float = 100.0, page_filter: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        分析元素之间的空间关系。

        :param max_distance: 最大距离阈值，超过此距离不建立关系
        :param page_filter: 仅分析指定页面，None 表示分析所有页面
        :return: 关系列表
        """
        self.relationships = []

        # 过滤数据
        if page_filter is not None:
            elements = [e for e in self.elements_data if e["page"] == page_filter]
        else:
            elements = self.elements_data

        total = len(elements)
        self.logger.info("开始分析 %d 个元素的空间关系", total)

        # 遍历所有元素对
        for i in range(total):
            for j in range(i + 1, total):
                elem1 = elements[i]
                elem2 = elements[j]

                # 计算距离
                distance = self.calculate_distance(elem1, elem2)

                # 只处理距离在阈值内的元素对
                if distance <= max_distance:
                    # 检查重叠
                    is_overlapping = self.check_overlap(elem1, elem2)

                    # 检查对齐
                    alignment = self.check_alignment(elem1, elem2)

                    # 构建关系记录
                    relationship = {
                        "element1_page": elem1["page"],
                        "element1_type": elem1["type"],
                        "element1_text": elem1["text"][:20],
                        "element1_x0": elem1["x0"],
                        "element1_y0": elem1["y0"],
                        "element2_page": elem2["page"],
                        "element2_type": elem2["type"],
                        "element2_text": elem2["text"][:20],
                        "element2_x0": elem2["x0"],
                        "element2_y0": elem2["y0"],
                        "distance": distance,
                        "is_overlapping": is_overlapping,
                        "left_aligned": alignment["left_aligned"],
                        "right_aligned": alignment["right_aligned"],
                        "top_aligned": alignment["top_aligned"],
                        "bottom_aligned": alignment["bottom_aligned"],
                        "h_center_aligned": alignment["h_center_aligned"],
                        "v_center_aligned": alignment["v_center_aligned"],
                    }

                    self.relationships.append(relationship)

        self.logger.info("分析完成，找到 %d 个关系", len(self.relationships))
        return self.relationships

    def analyze_color_relationships(
        self, page_filter: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        分析相同颜色的元素关系。

        :param page_filter: 仅分析指定页面，None 表示分析所有页面
        :return: 颜色关系列表
        """
        color_groups: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}

        # 过滤数据
        if page_filter is not None:
            elements = [e for e in self.elements_data if e["page"] == page_filter]
        else:
            elements = self.elements_data

        # 按颜色分组
        for elem in elements:
            color_key = (
                elem.get("stroking_color", ""),
                elem.get("non_stroking_color", ""),
            )
            if color_key not in color_groups:
                color_groups[color_key] = []
            color_groups[color_key].append(elem)

        # 生成颜色关系报告
        color_relationships = []
        for color_key, group_elements in color_groups.items():
            if len(group_elements) > 1:
                relationship = {
                    "stroking_color": color_key[0],
                    "non_stroking_color": color_key[1],
                    "element_count": len(group_elements),
                    "pages": list(set(e["page"] for e in group_elements)),
                    "types": list(set(e["type"] for e in group_elements)),
                }
                color_relationships.append(relationship)

        self.logger.info("找到 %d 个颜色组", len(color_relationships))
        return color_relationships

    def get_relationships(self) -> List[Dict[str, Any]]:
        """
        获取已分析的关系数据。

        :return: 关系数据列表
        """
        return self.relationships


if __name__ == "__main__":
    # 测试代码
    from logging_config import setup_logger

    test_logger = setup_logger(log_level=logging.INFO)
    analyzer = DataAnalyzer(test_logger)

    # 测试数据
    test_data = [
        {
            "page": 1,
            "type": "text",
            "text": "Hello",
            "x0": 100.0,
            "y0": 200.0,
            "x1": 150.0,
            "y1": 220.0,
            "stroking_color": "0,0,0",
            "non_stroking_color": "0,0,0",
        },
        {
            "page": 1,
            "type": "text",
            "text": "World",
            "x0": 160.0,
            "y0": 200.0,
            "x1": 210.0,
            "y1": 220.0,
            "stroking_color": "0,0,0",
            "non_stroking_color": "0,0,0",
        },
        {
            "page": 1,
            "type": "line",
            "text": "line_0",
            "x0": 100.0,
            "y0": 230.0,
            "x1": 210.0,
            "y1": 230.0,
            "stroking_color": "1,0,0",
            "non_stroking_color": "",
        },
    ]

    # 加载数据
    analyzer.load_data(test_data)

    # 分析空间关系
    relationships = analyzer.analyze_spatial_relationships(max_distance=100.0)
    test_logger.info("找到 %d 个空间关系", len(relationships))

    # 分析颜色关系
    color_rels = analyzer.analyze_color_relationships()
    test_logger.info("找到 %d 个颜色组", len(color_rels))
