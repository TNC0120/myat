"""
日志工具类
支持彩色输出、文件记录、按模块分级
"""
import os
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
import colorlog


class Logger:
    """日志管理类"""
    
    def __init__(self, name: str = 'AutoTest', level: str = 'INFO'):
        """
        初始化日志器
        :param name: 日志器名称
        :param level: 日志级别
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.upper()))
        
        # 避免重复添加handler
        if not self.logger.handlers:
            self._setup_handlers()
    
    def _setup_handlers(self):
        """配置日志处理器"""
        # 创建日志目录
        log_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            'reports', 'logs'
        )
        os.makedirs(log_dir, exist_ok=True)
        
        # 日志文件路径（按日期命名）
        log_file = os.path.join(
            log_dir,
            f"{datetime.now().strftime('%Y-%m-%d')}.log"
        )
        
        # 控制台处理器（彩色输出）
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)
        
        # 彩色格式
        console_formatter = colorlog.ColoredFormatter(
            fmt='%(log_color)s[%(asctime)s] [%(levelname)s] [%(filename)s:%(lineno)d] - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            log_colors={
                'DEBUG': 'cyan',
                'INFO': 'green',
                'WARNING': 'yellow',
                'ERROR': 'red',
                'CRITICAL': 'red,bg_white',
            }
        )
        console_handler.setFormatter(console_formatter)
        
        # 文件处理器（支持日志轮转）
        file_handler = RotatingFileHandler(
            filename=log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.INFO)
        
        # 文件格式
        file_formatter = logging.Formatter(
            fmt='[%(asctime)s] [%(levelname)s] [%(filename)s:%(lineno)d] - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        
        # 添加处理器
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
    
    def debug(self, message: str):
        """输出DEBUG级别日志"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """输出INFO级别日志"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """输出WARNING级别日志"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """输出ERROR级别日志"""
        self.logger.error(message)
    
    def critical(self, message: str):
        """输出CRITICAL级别日志"""
        self.logger.critical(message)
    
    def log_request(self, method: str, url: str, **kwargs):
        """
        记录HTTP请求信息
        :param method: 请求方法
        :param url: 请求URL
        :param kwargs: 其他请求参数
        """
        log_msg = f"\n{'='*80}\n请求方法: {method}\n请求URL: {url}\n"
        
        if 'headers' in kwargs and kwargs['headers']:
            log_msg += f"请求头: {kwargs['headers']}\n"
        
        if 'params' in kwargs and kwargs['params']:
            log_msg += f"请求参数: {kwargs['params']}\n"
        
        if 'json' in kwargs and kwargs['json']:
            log_msg += f"请求体(JSON): {kwargs['json']}\n"
        
        if 'data' in kwargs and kwargs['data']:
            log_msg += f"请求体(Data): {kwargs['data']}\n"
        
        if 'files' in kwargs and kwargs['files']:
            log_msg += f"上传文件: {list(kwargs['files'].keys())}\n"
        
        log_msg += f"{'='*80}"
        self.info(log_msg)
    
    def log_response(self, response):
        """
        记录HTTP响应信息
        :param response: Response对象
        """
        log_msg = f"\n{'='*80}\n响应状态码: {response.status_code}\n"
        log_msg += f"响应头: {dict(response.headers)}\n"
        
        try:
            # 尝试解析JSON响应
            log_msg += f"响应体: {response.json()}\n"
        except:
            # 非JSON响应
            log_msg += f"响应体: {response.text[:500]}\n"
        
        log_msg += f"响应时间: {response.elapsed.total_seconds()}s\n"
        log_msg += f"{'='*80}"
        self.info(log_msg)


# 创建全局日志实例
logger = Logger()
