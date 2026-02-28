"""
数据库操作工具类
支持MySQL和Redis
"""
import pymysql
import redis
from typing import List, Dict, Any, Optional
from config.settings import settings
from utils.logger import logger


class MySQLHelper:
    """MySQL数据库操作类"""
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        初始化MySQL连接
        :param config: 数据库配置，不传则使用默认配置
        """
        self.config = config or settings.db_config
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """建立数据库连接"""
        try:
            self.conn = pymysql.connect(
                host=self.config['host'],
                port=self.config['port'],
                user=self.config['user'],
                password=self.config['password'],
                database=self.config['database'],
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            self.cursor = self.conn.cursor()
            logger.info(f"MySQL连接成功: {self.config['host']}:{self.config['port']}")
        except Exception as e:
            logger.error(f"MySQL连接失败: {e}")
            raise
    
    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            logger.info("MySQL连接已关闭")
    
    def execute(self, sql: str, params: tuple = None) -> int:
        """
        执行SQL语句（INSERT/UPDATE/DELETE）
        :param sql: SQL语句
        :param params: 参数
        :return: 影响的行数
        """
        try:
            if not self.conn:
                self.connect()
            
            affected_rows = self.cursor.execute(sql, params)
            self.conn.commit()
            logger.info(f"执行SQL成功，影响行数: {affected_rows}")
            return affected_rows
        except Exception as e:
            self.conn.rollback()
            logger.error(f"执行SQL失败: {e}\nSQL: {sql}")
            raise
    
    def query_one(self, sql: str, params: tuple = None) -> Optional[Dict]:
        """
        查询单条记录
        :param sql: SQL语句
        :param params: 参数
        :return: 查询结果（字典）
        """
        try:
            if not self.conn:
                self.connect()
            
            self.cursor.execute(sql, params)
            result = self.cursor.fetchone()
            logger.info(f"查询单条记录成功: {result}")
            return result
        except Exception as e:
            logger.error(f"查询失败: {e}\nSQL: {sql}")
            raise
    
    def query_all(self, sql: str, params: tuple = None) -> List[Dict]:
        """
        查询多条记录
        :param sql: SQL语句
        :param params: 参数
        :return: 查询结果（字典列表）
        """
        try:
            if not self.conn:
                self.connect()
            
            self.cursor.execute(sql, params)
            results = self.cursor.fetchall()
            logger.info(f"查询多条记录成功，共{len(results)}条")
            return results
        except Exception as e:
            logger.error(f"查询失败: {e}\nSQL: {sql}")
            raise
    
    def __enter__(self):
        """上下文管理器入口"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close()


class RedisHelper:
    """Redis操作类"""
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        初始化Redis连接
        :param config: Redis配置，不传则使用默认配置
        """
        self.config = config or settings.redis_config
        self.client = None
    
    def connect(self):
        """建立Redis连接"""
        try:
            self.client = redis.Redis(
                host=self.config['host'],
                port=self.config['port'],
                password=self.config['password'] if self.config['password'] else None,
                db=self.config['db'],
                decode_responses=True
            )
            # 测试连接
            self.client.ping()
            logger.info(f"Redis连接成功: {self.config['host']}:{self.config['port']}")
        except Exception as e:
            logger.error(f"Redis连接失败: {e}")
            raise
    
    def close(self):
        """关闭Redis连接"""
        if self.client:
            self.client.close()
            logger.info("Redis连接已关闭")
    
    def set(self, key: str, value: str, ex: int = None) -> bool:
        """
        设置键值
        :param key: 键
        :param value: 值
        :param ex: 过期时间（秒）
        :return: 是否成功
        """
        try:
            if not self.client:
                self.connect()
            
            return self.client.set(key, value, ex=ex)
        except Exception as e:
            logger.error(f"Redis SET失败: {e}")
            raise
    
    def get(self, key: str) -> Optional[str]:
        """
        获取键值
        :param key: 键
        :return: 值
        """
        try:
            if not self.client:
                self.connect()
            
            return self.client.get(key)
        except Exception as e:
            logger.error(f"Redis GET失败: {e}")
            raise
    
    def delete(self, *keys: str) -> int:
        """
        删除键
        :param keys: 键列表
        :return: 删除的键数量
        """
        try:
            if not self.client:
                self.connect()
            
            return self.client.delete(*keys)
        except Exception as e:
            logger.error(f"Redis DELETE失败: {e}")
            raise
    
    def exists(self, key: str) -> bool:
        """
        判断键是否存在
        :param key: 键
        :return: 是否存在
        """
        try:
            if not self.client:
                self.connect()
            
            return self.client.exists(key) > 0
        except Exception as e:
            logger.error(f"Redis EXISTS失败: {e}")
            raise
    
    def __enter__(self):
        """上下文管理器入口"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close()


# 创建全局实例
mysql_helper = MySQLHelper()
redis_helper = RedisHelper()
