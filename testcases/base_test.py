"""
基础测试类
提供测试用例执行的基础功能
"""
import pytest
from typing import Dict, Any, List
from core.http_client import http_client
from core.assertions import assertions
from utils.logger import logger
from utils.file_helper import file_helper
from utils.data_helper import data_helper
from utils.crypto_helper import crypto


class BaseTest:
    """基础测试类"""
    
    # 全局变量存储（用于用例间数据传递）
    global_vars = {}
    
    @classmethod
    def setup_class(cls):
        """
        测试类初始化
        在所有测试方法执行前调用一次
        """
        logger.info(f"========== 开始执行测试类: {cls.__name__} ==========")
        cls.global_vars = {}
    
    @classmethod
    def teardown_class(cls):
        """
        测试类清理
        在所有测试方法执行后调用一次
        """
        logger.info(f"========== 测试类执行完成: {cls.__name__} ==========")
    
    def setup_method(self):
        """
        测试方法初始化
        在每个测试方法执行前调用
        """
        pass
    
    def teardown_method(self):
        """
        测试方法清理
        在每个测试方法执行后调用
        """
        pass
    
    def load_test_data(self, file_name: str) -> List[Dict]:
        """
        加载测试数据
        :param file_name: 数据文件名（YAML格式）
        :return: 测试用例列表
        """
        file_path = file_helper.get_data_path(file_name)
        data = file_helper.read_yaml(file_path)
        return data.get('test_cases', [])
    
    def execute_setup(self, setup_steps: List[Dict]):
        """
        执行setup步骤（前置操作）
        :param setup_steps: setup步骤列表
        """
        if not setup_steps:
            return
        
        for step in setup_steps:
            action = step.get('action')
            
            if action == 'set_variable':
                name = step.get('name')
                value_type = step.get('value_type')
                value = step.get('value')
                
                # 根据类型生成变量值
                if value_type == 'md5':
                    self.global_vars[name] = crypto.md5(value)
                elif value_type == 'random_name':
                    self.global_vars[name] = data_helper.generate_random_name()
                elif value_type == 'random_email':
                    self.global_vars[name] = data_helper.generate_random_email()
                elif value_type == 'random_phone':
                    self.global_vars[name] = data_helper.generate_random_phone()
                else:
                    self.global_vars[name] = value
                
                logger.info(f"设置变量: {name} = {self.global_vars[name]}")
    
    def execute_request(self, request_config: Dict) -> Any:
        """
        执行HTTP请求
        :param request_config: 请求配置
        :return: Response对象
        """
        method = request_config.get('method', 'GET')
        url = request_config.get('url')
        params = request_config.get('params')
        data = request_config.get('data')
        json_data = request_config.get('json')
        headers = request_config.get('headers')
        files = request_config.get('files')
        
        # 替换变量
        if params:
            params = data_helper.replace_dict_variables(params, self.global_vars)
        if data:
            data = data_helper.replace_dict_variables(data, self.global_vars)
        if json_data:
            json_data = data_helper.replace_dict_variables(json_data, self.global_vars)
        if headers:
            headers = data_helper.replace_dict_variables(headers, self.global_vars)
        
        # 处理文件上传
        if files:
            file_objects = {}
            for key, value in files.items():
                if isinstance(value, str):
                    file_path = file_helper.get_test_file_path(value)
                    file_objects[key] = open(file_path, 'rb')
                elif isinstance(value, list):
                    file_objects[key] = [open(file_helper.get_test_file_path(f), 'rb') for f in value]
            
            response = http_client.request(
                method=method,
                url=url,
                params=params,
                data=data,
                headers=headers,
                files=file_objects
            )
            
            # 关闭文件
            for file_obj in file_objects.values():
                if isinstance(file_obj, list):
                    for f in file_obj:
                        f.close()
                else:
                    file_obj.close()
        else:
            response = http_client.request(
                method=method,
                url=url,
                params=params,
                data=data,
                json=json_data,
                headers=headers
            )
        
        return response
    
    def execute_validate(self, response: Any, validate_rules: List[Dict]):
        """
        执行断言验证
        :param response: Response对象
        :param validate_rules: 验证规则列表
        """
        if not validate_rules:
            return
        
        for rule in validate_rules:
            validate_type = rule.get('type')
            
            if validate_type == 'status_code':
                assertions.assert_status_code(response, rule.get('expected'))
            
            elif validate_type == 'json_value':
                assertions.assert_json_value(
                    response,
                    rule.get('json_path'),
                    rule.get('expected')
                )
            
            elif validate_type == 'json_contains_key':
                assertions.assert_json_contains_key(response, rule.get('key'))
            
            elif validate_type == 'json_type':
                expected_type_name = rule.get('expected_type')
                type_mapping = {
                    'int': int,
                    'str': str,
                    'list': list,
                    'dict': dict,
                    'bool': bool
                }
                expected_type = type_mapping.get(expected_type_name, str)
                assertions.assert_json_type(response, rule.get('json_path'), expected_type)
            
            elif validate_type == 'json_length':
                assertions.assert_json_length(
                    response,
                    rule.get('json_path'),
                    rule.get('expected')
                )
            
            elif validate_type == 'in_response':
                assertions.assert_in_response(response, rule.get('expected'))
            
            elif validate_type == 'response_time':
                assertions.assert_response_time(response, rule.get('max_time'))
    
    def execute_extract(self, response: Any, extract_rules: List[Dict]):
        """
        提取响应数据到全局变量
        :param response: Response对象
        :param extract_rules: 提取规则列表
        """
        if not extract_rules:
            return
        
        for rule in extract_rules:
            name = rule.get('name')
            json_path = rule.get('json_path')
            
            try:
                data = response.json()
                value = data_helper.extract_by_jmespath(data, json_path)
                self.global_vars[name] = value
                logger.info(f"提取变量: {name} = {value}")
            except Exception as e:
                logger.error(f"提取变量失败: {e}")
    
    def run_test_case(self, case_data: Dict):
        """
        运行单个测试用例
        :param case_data: 用例数据
        """
        case_id = case_data.get('case_id')
        case_name = case_data.get('case_name')
        
        logger.info(f"---------- 开始执行用例: {case_id} - {case_name} ----------")
        
        # 执行setup
        setup_steps = case_data.get('setup', [])
        self.execute_setup(setup_steps)
        
        # 执行请求
        request_config = case_data.get('request', {})
        response = self.execute_request(request_config)
        
        # 执行验证
        validate_rules = case_data.get('validate', [])
        self.execute_validate(response, validate_rules)
        
        # 提取数据
        extract_rules = case_data.get('extract', [])
        self.execute_extract(response, extract_rules)
        
        logger.info(f"---------- 用例执行完成: {case_id} - {case_name} ----------")
