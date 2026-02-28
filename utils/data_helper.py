"""
数据处理工具类
支持JSONPath提取、数据替换、随机数据生成等
"""
import re
import jmespath
from typing import Any, Dict, List
from faker import Faker
from utils.logger import logger


class DataHelper:
    """数据处理工具类"""
    
    def __init__(self):
        """初始化Faker实例"""
        self.fake = Faker(locale='zh_CN')
    
    @staticmethod
    def extract_by_jmespath(data: Dict, expression: str) -> Any:
        """
        使用JMESPath提取数据
        :param data: 源数据
        :param expression: JMESPath表达式
        :return: 提取的数据
        """
        try:
            result = jmespath.search(expression, data)
            logger.debug(f"JMESPath提取: {expression} -> {result}")
            return result
        except Exception as e:
            logger.error(f"JMESPath提取失败: {e}")
            raise
    
    @staticmethod
    def replace_variables(text: str, variables: Dict[str, Any]) -> str:
        """
        替换文本中的变量
        格式: ${variable_name}
        :param text: 原始文本
        :param variables: 变量字典
        :return: 替换后的文本
        """
        if not isinstance(text, str):
            return text
        
        pattern = r'\$\{(\w+)\}'
        
        def replace(match):
            var_name = match.group(1)
            if var_name in variables:
                return str(variables[var_name])
            return match.group(0)
        
        result = re.sub(pattern, replace, text)
        logger.debug(f"变量替换: {text} -> {result}")
        return result
    
    @staticmethod
    def replace_dict_variables(data: Dict, variables: Dict[str, Any]) -> Dict:
        """
        递归替换字典中的变量
        :param data: 原始数据
        :param variables: 变量字典
        :return: 替换后的数据
        """
        if isinstance(data, dict):
            return {k: DataHelper.replace_dict_variables(v, variables) for k, v in data.items()}
        elif isinstance(data, list):
            return [DataHelper.replace_dict_variables(item, variables) for item in data]
        elif isinstance(data, str):
            return DataHelper.replace_variables(data, variables)
        else:
            return data
    
    def generate_random_name(self) -> str:
        """生成随机姓名"""
        return self.fake.name()
    
    def generate_random_phone(self) -> str:
        """生成随机手机号"""
        return self.fake.phone_number()
    
    def generate_random_email(self) -> str:
        """生成随机邮箱"""
        return self.fake.email()
    
    def generate_random_address(self) -> str:
        """生成随机地址"""
        return self.fake.address()
    
    def generate_random_id_card(self) -> str:
        """生成随机身份证号"""
        return self.fake.ssn()
    
    @staticmethod
    def merge_dict(base: Dict, update: Dict) -> Dict:
        """
        合并字典（深度合并）
        :param base: 基础字典
        :param update: 更新字典
        :return: 合并后的字典
        """
        result = base.copy()
        
        for key, value in update.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = DataHelper.merge_dict(result[key], value)
            else:
                result[key] = value
        
        return result
    
    @staticmethod
    def filter_none_values(data: Dict) -> Dict:
        """
        过滤字典中的None值
        :param data: 原始字典
        :return: 过滤后的字典
        """
        return {k: v for k, v in data.items() if v is not None}
    
    @staticmethod
    def dict_to_query_string(params: Dict) -> str:
        """
        将字典转换为URL查询字符串
        :param params: 参数字典
        :return: 查询字符串
        """
        if not params:
            return ""
        
        query_parts = []
        for key, value in params.items():
            if value is not None:
                query_parts.append(f"{key}={value}")
        
        return "&".join(query_parts)


# 创建全局实例
data_helper = DataHelper()
