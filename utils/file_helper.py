"""
文件处理工具类
支持YAML、Excel、JSON等文件的读写
"""
import os
import yaml
import json
from typing import Any, Dict, List
from openpyxl import load_workbook
from utils.logger import logger


class FileHelper:
    """文件处理工具类"""
    
    @staticmethod
    def read_yaml(file_path: str) -> Dict[str, Any]:
        """
        读取YAML文件
        :param file_path: 文件路径
        :return: 字典数据
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            logger.info(f"读取YAML文件成功: {file_path}")
            return data
        except Exception as e:
            logger.error(f"读取YAML文件失败: {e}")
            raise
    
    @staticmethod
    def write_yaml(file_path: str, data: Dict[str, Any]):
        """
        写入YAML文件
        :param file_path: 文件路径
        :param data: 数据
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
            logger.info(f"写入YAML文件成功: {file_path}")
        except Exception as e:
            logger.error(f"写入YAML文件失败: {e}")
            raise
    
    @staticmethod
    def read_json(file_path: str) -> Dict[str, Any]:
        """
        读取JSON文件
        :param file_path: 文件路径
        :return: 字典数据
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"读取JSON文件成功: {file_path}")
            return data
        except Exception as e:
            logger.error(f"读取JSON文件失败: {e}")
            raise
    
    @staticmethod
    def write_json(file_path: str, data: Dict[str, Any]):
        """
        写入JSON文件
        :param file_path: 文件路径
        :param data: 数据
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"写入JSON文件成功: {file_path}")
        except Exception as e:
            logger.error(f"写入JSON文件失败: {e}")
            raise
    
    @staticmethod
    def read_excel(file_path: str, sheet_name: str = None) -> List[Dict[str, Any]]:
        """
        读取Excel文件
        :param file_path: 文件路径
        :param sheet_name: 工作表名称，不传则读取第一个sheet
        :return: 数据列表（每行为一个字典）
        """
        try:
            workbook = load_workbook(file_path)
            
            # 获取工作表
            if sheet_name:
                sheet = workbook[sheet_name]
            else:
                sheet = workbook.active
            
            # 获取表头
            headers = [cell.value for cell in sheet[1]]
            
            # 读取数据
            data = []
            for row in sheet.iter_rows(min_row=2, values_only=True):
                row_data = dict(zip(headers, row))
                data.append(row_data)
            
            logger.info(f"读取Excel文件成功: {file_path}, 共{len(data)}条数据")
            return data
        except Exception as e:
            logger.error(f"读取Excel文件失败: {e}")
            raise
    
    @staticmethod
    def get_project_root() -> str:
        """
        获取项目根目录
        :return: 项目根目录路径
        """
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    @staticmethod
    def get_data_path(filename: str) -> str:
        """
        获取测试数据文件路径
        :param filename: 文件名
        :return: 完整路径
        """
        return os.path.join(
            FileHelper.get_project_root(),
            'data', 'test_data',
            filename
        )
    
    @staticmethod
    def get_test_file_path(filename: str) -> str:
        """
        获取测试文件路径
        :param filename: 文件名
        :return: 完整路径
        """
        return os.path.join(
            FileHelper.get_project_root(),
            'data', 'test_files',
            filename
        )


# 创建全局实例
file_helper = FileHelper()
