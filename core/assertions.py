"""
通用断言类
支持状态码、响应字段、数据类型等多种断言
"""
import requests
from typing import Any, Dict, List, Union
from utils.logger import logger
from utils.data_helper import data_helper


class Assertions:
    """断言工具类"""
    
    @staticmethod
    def assert_status_code(response: requests.Response, expected_code: int):
        """
        断言状态码
        :param response: Response对象
        :param expected_code: 期望的状态码
        """
        actual_code = response.status_code
        assert actual_code == expected_code, \
            f"状态码断言失败: 期望{expected_code}, 实际{actual_code}"
        logger.info(f"✓ 状态码断言通过: {actual_code}")
    
    @staticmethod
    def assert_in_response(response: requests.Response, expected_text: str):
        """
        断言响应文本包含指定内容
        :param response: Response对象
        :param expected_text: 期望包含的文本
        """
        assert expected_text in response.text, \
            f"响应内容断言失败: 未找到'{expected_text}'"
        logger.info(f"✓ 响应内容包含: {expected_text}")
    
    @staticmethod
    def assert_json_value(response: requests.Response, json_path: str, expected_value: Any):
        """
        断言JSON响应中指定路径的值
        :param response: Response对象
        :param json_path: JMESPath表达式
        :param expected_value: 期望的值
        """
        try:
            data = response.json()
            actual_value = data_helper.extract_by_jmespath(data, json_path)
            assert actual_value == expected_value, \
                f"JSON值断言失败: 路径'{json_path}', 期望'{expected_value}', 实际'{actual_value}'"
            logger.info(f"✓ JSON值断言通过: {json_path} = {actual_value}")
        except Exception as e:
            logger.error(f"JSON值断言失败: {e}")
            raise
    
    @staticmethod
    def assert_json_contains_key(response: requests.Response, key: str):
        """
        断言JSON响应包含指定键
        :param response: Response对象
        :param key: 键名（支持嵌套，如'data.user.id'）
        """
        try:
            data = response.json()
            keys = key.split('.')
            current = data
            
            for k in keys:
                assert k in current, f"JSON键断言失败: 未找到'{k}'"
                current = current[k]
            
            logger.info(f"✓ JSON键断言通过: {key}")
        except Exception as e:
            logger.error(f"JSON键断言失败: {e}")
            raise
    
    @staticmethod
    def assert_json_type(response: requests.Response, json_path: str, expected_type: type):
        """
        断言JSON响应中指定路径的数据类型
        :param response: Response对象
        :param json_path: JMESPath表达式
        :param expected_type: 期望的数据类型
        """
        try:
            data = response.json()
            actual_value = data_helper.extract_by_jmespath(data, json_path)
            assert isinstance(actual_value, expected_type), \
                f"JSON类型断言失败: 路径'{json_path}', 期望类型'{expected_type.__name__}', 实际类型'{type(actual_value).__name__}'"
            logger.info(f"✓ JSON类型断言通过: {json_path} 是 {expected_type.__name__}")
        except Exception as e:
            logger.error(f"JSON类型断言失败: {e}")
            raise
    
    @staticmethod
    def assert_json_length(response: requests.Response, json_path: str, expected_length: int):
        """
        断言JSON响应中列表的长度
        :param response: Response对象
        :param json_path: JMESPath表达式
        :param expected_length: 期望的长度
        """
        try:
            data = response.json()
            actual_value = data_helper.extract_by_jmespath(data, json_path)
            assert isinstance(actual_value, (list, dict, str)), \
                f"JSON长度断言失败: 路径'{json_path}'的值不是列表、字典或字符串"
            
            actual_length = len(actual_value)
            assert actual_length == expected_length, \
                f"JSON长度断言失败: 路径'{json_path}', 期望长度{expected_length}, 实际长度{actual_length}"
            logger.info(f"✓ JSON长度断言通过: {json_path} 长度为 {actual_length}")
        except Exception as e:
            logger.error(f"JSON长度断言失败: {e}")
            raise
    
    @staticmethod
    def assert_headers_contain(response: requests.Response, header_name: str, expected_value: str = None):
        """
        断言响应头包含指定字段
        :param response: Response对象
        :param header_name: 响应头字段名
        :param expected_value: 期望的值（可选）
        """
        headers = dict(response.headers)
        assert header_name in headers, f"响应头断言失败: 未找到'{header_name}'"
        
        if expected_value:
            actual_value = headers[header_name]
            assert actual_value == expected_value, \
                f"响应头值断言失败: '{header_name}', 期望'{expected_value}', 实际'{actual_value}'"
            logger.info(f"✓ 响应头断言通过: {header_name} = {actual_value}")
        else:
            logger.info(f"✓ 响应头包含: {header_name}")
    
    @staticmethod
    def assert_response_time(response: requests.Response, max_time: float):
        """
        断言响应时间不超过指定值
        :param response: Response对象
        :param max_time: 最大响应时间（秒）
        """
        actual_time = response.elapsed.total_seconds()
        assert actual_time <= max_time, \
            f"响应时间断言失败: 期望不超过{max_time}秒, 实际{actual_time}秒"
        logger.info(f"✓ 响应时间断言通过: {actual_time}秒 <= {max_time}秒")
    
    @staticmethod
    def assert_success_response(response: requests.Response, code_key: str = 'code', success_code: Any = 0):
        """
        断言响应成功（通用业务码断言）
        :param response: Response对象
        :param code_key: 业务码字段名
        :param success_code: 成功的业务码值
        """
        try:
            data = response.json()
            actual_code = data.get(code_key)
            assert actual_code == success_code, \
                f"业务码断言失败: 期望{success_code}, 实际{actual_code}, 消息: {data.get('message', '')}"
            logger.info(f"✓ 业务码断言通过: {code_key} = {actual_code}")
        except Exception as e:
            logger.error(f"业务码断言失败: {e}")
            raise
    
    @staticmethod
    def assert_schema(response: requests.Response, expected_schema: Dict):
        """
        断言响应数据结构（简单schema验证）
        :param response: Response对象
        :param expected_schema: 期望的数据结构
        """
        try:
            data = response.json()
            Assertions._validate_schema(data, expected_schema)
            logger.info("✓ Schema断言通过")
        except Exception as e:
            logger.error(f"Schema断言失败: {e}")
            raise
    
    @staticmethod
    def _validate_schema(data: Any, schema: Any):
        """
        递归验证数据结构
        :param data: 实际数据
        :param schema: 期望的结构
        """
        if isinstance(schema, dict):
            assert isinstance(data, dict), f"类型不匹配: 期望dict, 实际{type(data).__name__}"
            for key, value_schema in schema.items():
                assert key in data, f"缺少字段: {key}"
                Assertions._validate_schema(data[key], value_schema)
        elif isinstance(schema, list):
            assert isinstance(data, list), f"类型不匹配: 期望list, 实际{type(data).__name__}"
            if schema:
                for item in data:
                    Assertions._validate_schema(item, schema[0])
        elif isinstance(schema, type):
            assert isinstance(data, schema), \
                f"类型不匹配: 期望{schema.__name__}, 实际{type(data).__name__}"


# 创建全局断言实例
assertions = Assertions()
