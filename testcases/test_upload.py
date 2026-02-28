"""
文件上传接口测试用例
"""
import pytest
import allure
from testcases.base_test import BaseTest


@allure.feature("文件管理")
@allure.story("文件上传")
class TestUpload(BaseTest):
    """文件上传接口测试类"""
    
    @classmethod
    def setup_class(cls):
        """初始化测试类"""
        super().setup_class()
        cls.test_data = cls().load_test_data('upload_cases.yaml')
        
        # 执行登录获取token（前置依赖）
        login_data = cls().load_test_data('login_cases.yaml')
        login_case = [c for c in login_data if c['case_id'] == 'login_001'][0]
        cls().run_test_case(login_case)
    
    @allure.title("上传图片文件-成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.upload
    @pytest.mark.smoke
    def test_upload_image(self):
        """测试上传图片文件"""
        case = [c for c in self.test_data if c['case_id'] == 'upload_001'][0]
        self.run_test_case(case)
    
    @allure.title("上传文档文件-成功")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.upload
    def test_upload_document(self):
        """测试上传文档文件"""
        case = [c for c in self.test_data if c['case_id'] == 'upload_002'][0]
        self.run_test_case(case)
    
    @allure.title("上传文件-文件过大")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.upload
    def test_upload_large_file(self):
        """测试上传大文件"""
        case = [c for c in self.test_data if c['case_id'] == 'upload_003'][0]
        self.run_test_case(case)
    
    @allure.title("上传文件-未授权")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.upload
    @pytest.mark.security
    def test_upload_unauthorized(self):
        """测试未授权上传"""
        case = [c for c in self.test_data if c['case_id'] == 'upload_004'][0]
        self.run_test_case(case)
    
    @allure.title("批量上传文件-成功")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.upload
    def test_batch_upload(self):
        """测试批量上传文件"""
        case = [c for c in self.test_data if c['case_id'] == 'upload_005'][0]
        self.run_test_case(case)


if __name__ == '__main__':
    pytest.main(['-v', '-s', __file__, '--alluredir=../reports/allure-results'])
