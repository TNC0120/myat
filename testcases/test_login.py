"""
登录接口测试用例
"""
import pytest
import allure
from testcases.base_test import BaseTest


@allure.feature("用户认证")
@allure.story("登录功能")
class TestLogin(BaseTest):
    """登录接口测试类"""
    
    @classmethod
    def setup_class(cls):
        """初始化测试类"""
        super().setup_class()
        cls.test_data = cls().load_test_data('login_cases.yaml')
    
    @allure.title("正常登录-账号密码正确")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_success(self):
        """测试正常登录"""
        case = [c for c in self.test_data if c['case_id'] == 'login_001'][0]
        self.run_test_case(case)
    
    @allure.title("登录失败-密码错误")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.login
    def test_login_wrong_password(self):
        """测试密码错误"""
        case = [c for c in self.test_data if c['case_id'] == 'login_002'][0]
        self.run_test_case(case)
    
    @allure.title("登录失败-用户名为空")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    def test_login_empty_username(self):
        """测试用户名为空"""
        case = [c for c in self.test_data if c['case_id'] == 'login_003'][0]
        self.run_test_case(case)
    
    @allure.title("登录失败-密码为空")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    def test_login_empty_password(self):
        """测试密码为空"""
        case = [c for c in self.test_data if c['case_id'] == 'login_004'][0]
        self.run_test_case(case)
    
    @allure.title("加密登录-MD5密码")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    @pytest.mark.crypto
    def test_login_with_md5(self):
        """测试MD5加密登录"""
        case = [c for c in self.test_data if c['case_id'] == 'login_005'][0]
        self.run_test_case(case)


if __name__ == '__main__':
    pytest.main(['-v', '-s', __file__, '--alluredir=../reports/allure-results'])
