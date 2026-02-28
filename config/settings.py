"""
配置管理类
负责加载和管理配置信息
"""
import os
import yaml
from typing import Any, Dict


class Settings:
    """配置管理类"""
    
    def __init__(self):
        """初始化配置"""
        self.config_path = os.path.join(
            os.path.dirname(__file__), 
            'config.yaml'
        )
        self._config = self._load_config()
        self._env = os.getenv('TEST_ENV', self._config['default_env'])
        
    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except Exception as e:
            raise Exception(f"加载配置文件失败: {e}")
    
    @property
    def env(self) -> str:
        """获取当前环境"""
        return self._env
    
    @env.setter
    def env(self, value: str):
        """设置环境"""
        if value not in self._config['environments']:
            raise ValueError(f"不支持的环境: {value}")
        self._env = value
    
    @property
    def base_url(self) -> str:
        """获取基础URL"""
        return self._config['environments'][self._env]['base_url']
    
    @property
    def db_config(self) -> Dict[str, Any]:
        """获取数据库配置"""
        return self._config['environments'][self._env]['db']
    
    @property
    def redis_config(self) -> Dict[str, Any]:
        """获取Redis配置"""
        return self._config['environments'][self._env]['redis']
    
    @property
    def timeout(self) -> int:
        """获取请求超时时间"""
        return self._config['global']['timeout']
    
    @property
    def retry_times(self) -> int:
        """获取重试次数"""
        return self._config['global']['retry_times']
    
    @property
    def log_level(self) -> str:
        """获取日志级别"""
        return self._config['global']['log_level']
    
    @property
    def crypto_config(self) -> Dict[str, str]:
        """获取加密配置"""
        return self._config['crypto']
    
    @property
    def report_config(self) -> Dict[str, str]:
        """获取报告配置"""
        return self._config['report']
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置项
        支持嵌套获取，如: environments.dev.base_url
        """
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value


# 创建全局配置实例
settings = Settings()
