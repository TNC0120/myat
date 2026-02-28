"""
核心层初始化文件
"""
from .http_client import http_client, HttpClient
from .assertions import assertions, Assertions

__all__ = [
    'http_client',
    'HttpClient',
    'assertions',
    'Assertions'
]
