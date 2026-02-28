"""
用户接口测试用例
"""
import pytest
import allure
from testcases.base_test import BaseTest


@allure.feature("用户管理")
@allure.story("用户CRUD")
class TestUser(BaseTest):
    """用户接口测试类"""
    
    @classmethod
    def setup_class(cls):
        """初始化测试类"""
        super().setup_class()
        cls.test_data = cls().load_test_data('user_cases.yaml')
        
        # 执行登录获取token（前置依赖）
        login_data = cls().load_test_data('login_cases.yaml')
        login_case = [c for c in login_data if c['case_id'] == 'login_001'][0]
        cls().run_test_case(login_case)
    
    @allure.title("获取用户信息-成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.user
    def test_get_user_info(self):
        """测试获取用户信息"""
        case = [c for c in self.test_data if c['case_id'] == 'user_001'][0]
        self.run_test_case(case)
    
    @allure.title("创建用户-成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.user
    @pytest.mark.smoke
    def test_create_user(self):
        """测试创建用户"""
        case = [c for c in self.test_data if c['case_id'] == 'user_002'][0]
        self.run_test_case(case)
    
    @allure.title("更新用户信息-成功")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.user
    def test_update_user(self):
        """测试更新用户信息"""
        # 先创建用户
        create_case = [c for c in self.test_data if c['case_id'] == 'user_002'][0]
        self.run_test_case(create_case)
        
        # 再更新用户
        case = [c for c in self.test_data if c['case_id'] == 'user_003'][0]
        self.run_test_case(case)
    
    @allure.title("删除用户-成功")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.user
    def test_delete_user(self):
        """测试删除用户"""
        # 先创建用户
        create_case = [c for c in self.test_data if c['case_id'] == 'user_002'][0]
        self.run_test_case(create_case)
        
        # 再删除用户
        case = [c for c in self.test_data if c['case_id'] == 'user_004'][0]
        self.run_test_case(case)
    
    @allure.title("获取用户列表-分页查询")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.user
    def test_get_user_list(self):
        """测试获取用户列表"""
        case = [c for c in self.test_data if c['case_id'] == 'user_005'][0]
        self.run_test_case(case)
    
    @allure.title("获取用户信息-未授权")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.user
    @pytest.mark.security
    def test_get_user_info_unauthorized(self):
        """测试未授权访问"""
        case = [c for c in self.test_data if c['case_id'] == 'user_006'][0]
        self.run_test_case(case)


if __name__ == '__main__':
    pytest.main(['-v', '-s', __file__, '--alluredir=../reports/allure-results'])
