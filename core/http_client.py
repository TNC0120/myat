"""
HTTP客户端封装
支持GET/POST/PUT/DELETE请求，自动记录日志
"""
import requests
from typing import Any, Dict, Optional
from config.settings import settings
from utils.logger import logger
from utils.data_helper import data_helper


class HttpClient:
    """HTTP客户端类"""
    
    def __init__(self, base_url: str = None):
        """
        初始化HTTP客户端
        :param base_url: 基础URL，不传则使用配置中的base_url
        """
        self.base_url = base_url or settings.base_url
        self.session = requests.Session()
        self.timeout = settings.timeout
        
        # 全局请求头（可动态修改）
        self.headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'AutoTest/1.0'
        }
    
    def set_headers(self, headers: Dict[str, str]):
        """
        设置全局请求头
        :param headers: 请求头字典
        """
        self.headers.update(headers)
        logger.info(f"更新全局请求头: {headers}")
    
    def set_token(self, token: str, token_type: str = "Bearer"):
        """
        设置Token
        :param token: Token值
        :param token_type: Token类型（Bearer、JWT等）
        """
        self.headers['Authorization'] = f"{token_type} {token}"
        logger.info(f"设置Token: {token_type} {token[:20]}...")
    
    def set_cookie(self, cookies: Dict[str, str]):
        """
        设置Cookie
        :param cookies: Cookie字典
        """
        self.session.cookies.update(cookies)
        logger.info(f"设置Cookie: {cookies}")
    
    def request(
        self,
        method: str,
        url: str,
        params: Dict = None,
        data: Dict = None,
        json: Dict = None,
        headers: Dict = None,
        files: Dict = None,
        **kwargs
    ) -> requests.Response:
        """
        发送HTTP请求
        :param method: 请求方法
        :param url: 请求URL（相对路径或完整URL）
        :param params: URL参数
        :param data: 表单数据
        :param json: JSON数据
        :param headers: 请求头
        :param files: 上传文件
        :param kwargs: 其他requests参数
        :return: Response对象
        """
        # 拼接完整URL
        if not url.startswith('http'):
            url = f"{self.base_url.rstrip('/')}/{url.lstrip('/')}"
        
        # 合并请求头
        req_headers = self.headers.copy()
        if headers:
            req_headers.update(headers)
        
        # 记录请求日志
        logger.log_request(
            method=method.upper(),
            url=url,
            headers=req_headers,
            params=params,
            data=data,
            json=json,
            files=files
        )
        
        try:
            # 发送请求
            response = self.session.request(
                method=method.upper(),
                url=url,
                params=params,
                data=data,
                json=json,
                headers=req_headers,
                files=files,
                timeout=self.timeout,
                **kwargs
            )
            
            # 记录响应日志
            logger.log_response(response)
            
            return response
            
        except requests.exceptions.Timeout:
            logger.error(f"请求超时: {url}")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"请求失败: {e}")
            raise
    
    def get(self, url: str, params: Dict = None, **kwargs) -> requests.Response:
        """
        GET请求
        :param url: 请求URL
        :param params: URL参数
        :return: Response对象
        """
        return self.request('GET', url, params=params, **kwargs)
    
    def post(
        self,
        url: str,
        data: Dict = None,
        json: Dict = None,
        files: Dict = None,
        **kwargs
    ) -> requests.Response:
        """
        POST请求
        :param url: 请求URL
        :param data: 表单数据
        :param json: JSON数据
        :param files: 上传文件
        :return: Response对象
        """
        return self.request('POST', url, data=data, json=json, files=files, **kwargs)
    
    def put(self, url: str, data: Dict = None, json: Dict = None, **kwargs) -> requests.Response:
        """
        PUT请求
        :param url: 请求URL
        :param data: 表单数据
        :param json: JSON数据
        :return: Response对象
        """
        return self.request('PUT', url, data=data, json=json, **kwargs)
    
    def delete(self, url: str, params: Dict = None, **kwargs) -> requests.Response:
        """
        DELETE请求
        :param url: 请求URL
        :param params: URL参数
        :return: Response对象
        """
        return self.request('DELETE', url, params=params, **kwargs)
    
    def upload_file(
        self,
        url: str,
        file_path: str,
        file_param_name: str = 'file',
        data: Dict = None,
        **kwargs
    ) -> requests.Response:
        """
        上传文件
        :param url: 请求URL
        :param file_path: 文件路径
        :param file_param_name: 文件参数名
        :param data: 其他表单数据
        :return: Response对象
        """
        with open(file_path, 'rb') as f:
            files = {file_param_name: f}
            return self.post(url, data=data, files=files, **kwargs)
    
    def download_file(self, url: str, save_path: str, **kwargs) -> bool:
        """
        下载文件
        :param url: 请求URL
        :param save_path: 保存路径
        :return: 是否成功
        """
        try:
            response = self.get(url, stream=True, **kwargs)
            response.raise_for_status()
            
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            logger.info(f"文件下载成功: {save_path}")
            return True
        except Exception as e:
            logger.error(f"文件下载失败: {e}")
            return False


# 创建全局HTTP客户端实例
http_client = HttpClient()
