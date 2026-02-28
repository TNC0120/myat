"""
框架功能演示脚本
展示框架的核心功能和使用方法
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

from utils.logger import logger
from core.http_client import HttpClient
from core.assertions import Assertions
from utils.crypto_helper import CryptoHelper
from utils.data_helper import DataHelper
from config.settings import settings


def demo_http_client():
    """演示 HTTP 客户端功能"""
    logger.info("=" * 80)
    logger.info("演示 1: HTTP 客户端功能")
    logger.info("=" * 80)
    
    client = HttpClient()
    
    # 示例1: GET 请求
    logger.info("\n1. GET 请求示例")
    try:
        response = client.get(
            url="https://jsonplaceholder.typicode.com/posts/1"
        )
        logger.info(f"状态码: {response.status_code}")
        logger.info(f"响应数据: {response.json()}")
    except Exception as e:
        logger.error(f"请求失败: {str(e)}")
    
    # 示例2: POST 请求
    logger.info("\n2. POST 请求示例")
    try:
        response = client.post(
            url="https://jsonplaceholder.typicode.com/posts",
            json={
                "title": "测试标题",
                "body": "测试内容",
                "userId": 1
            }
        )
        logger.info(f"状态码: {response.status_code}")
        logger.info(f"响应数据: {response.json()}")
    except Exception as e:
        logger.error(f"请求失败: {str(e)}")


def demo_assertions():
    """演示断言功能"""
    logger.info("\n" + "=" * 80)
    logger.info("演示 2: 断言功能")
    logger.info("=" * 80)
    
    client = HttpClient()
    assertions = Assertions()
    
    # 发起请求
    response = client.get(
        url="https://jsonplaceholder.typicode.com/posts/1"
    )
    
    # 断言示例
    logger.info("\n1. 状态码断言")
    assertions.assert_status_code(response, 200)
    logger.info("✓ 状态码断言通过")
    
    logger.info("\n2. JSON 值断言")
    assertions.assert_json_value(response, "userId", 1)
    logger.info("✓ JSON 值断言通过")
    
    logger.info("\n3. JSON 包含键断言")
    assertions.assert_json_contains(response, ["id", "title", "body"])
    logger.info("✓ JSON 包含键断言通过")
    
    logger.info("\n4. 响应时间断言")
    assertions.assert_response_time(response, max_time=2000)
    logger.info("✓ 响应时间断言通过")


def demo_crypto():
    """演示加密解密功能"""
    logger.info("\n" + "=" * 80)
    logger.info("演示 3: 加密解密功能")
    logger.info("=" * 80)
    
    # MD5 加密
    logger.info("\n1. MD5 加密")
    text = "Hello World"
    md5_hash = CryptoHelper.md5_encrypt(text)
    logger.info(f"原文: {text}")
    logger.info(f"MD5: {md5_hash}")
    
    # AES 加密解密
    logger.info("\n2. AES 加密解密")
    key = "1234567890123456"  # 16字节密钥
    encrypted = CryptoHelper.aes_encrypt(text, key)
    logger.info(f"原文: {text}")
    logger.info(f"加密后: {encrypted}")
    
    decrypted = CryptoHelper.aes_decrypt(encrypted, key)
    logger.info(f"解密后: {decrypted}")
    
    # Base64 编码解码
    logger.info("\n3. Base64 编码解码")
    encoded = CryptoHelper.base64_encode(text)
    logger.info(f"原文: {text}")
    logger.info(f"编码后: {encoded}")
    
    decoded = CryptoHelper.base64_decode(encoded)
    logger.info(f"解码后: {decoded}")


def demo_data_helper():
    """演示数据处理功能"""
    logger.info("\n" + "=" * 80)
    logger.info("演示 4: 数据处理功能")
    logger.info("=" * 80)
    
    # 随机数据生成
    logger.info("\n1. 随机数据生成")
    logger.info(f"随机字符串: {DataHelper.random_string(10)}")
    logger.info(f"随机数字: {DataHelper.random_number(6)}")
    logger.info(f"随机姓名: {DataHelper.random_name()}")
    logger.info(f"随机邮箱: {DataHelper.random_email()}")
    logger.info(f"随机手机号: {DataHelper.random_phone()}")
    
    # JSON 路径提取
    logger.info("\n2. JSON 路径提取")
    data = {
        "code": 0,
        "data": {
            "user": {
                "id": 123,
                "name": "张三",
                "email": "zhangsan@example.com"
            },
            "token": "abc123xyz"
        }
    }
    logger.info(f"原始数据: {data}")
    logger.info(f"提取 code: {DataHelper.extract_json_value(data, 'code')}")
    logger.info(f"提取 user.id: {DataHelper.extract_json_value(data, 'data.user.id')}")
    logger.info(f"提取 user.name: {DataHelper.extract_json_value(data, 'data.user.name')}")
    logger.info(f"提取 token: {DataHelper.extract_json_value(data, 'data.token')}")
    
    # 时间戳
    logger.info("\n3. 时间戳生成")
    logger.info(f"当前时间戳(秒): {DataHelper.get_timestamp()}")
    logger.info(f"当前时间戳(毫秒): {DataHelper.get_timestamp(milliseconds=True)}")
    logger.info(f"当前日期时间: {DataHelper.get_current_datetime()}")


def demo_variable_replacement():
    """演示变量替换功能"""
    logger.info("\n" + "=" * 80)
    logger.info("演示 5: 变量替换功能")
    logger.info("=" * 80)
    
    # 设置变量
    variables = {
        "username": "admin",
        "password": "admin123",
        "user_id": 12345,
        "token": "Bearer abc123xyz"
    }
    
    # 带变量的请求数据
    request_data = {
        "url": "/api/users/${user_id}",
        "headers": {
            "Authorization": "${token}"
        },
        "body": {
            "username": "${username}",
            "password": "${password}"
        }
    }
    
    logger.info("\n1. 替换前:")
    logger.info(f"URL: {request_data['url']}")
    logger.info(f"Headers: {request_data['headers']}")
    logger.info(f"Body: {request_data['body']}")
    
    # 替换变量
    replaced_data = DataHelper.replace_variables(request_data, variables)
    
    logger.info("\n2. 替换后:")
    logger.info(f"URL: {replaced_data['url']}")
    logger.info(f"Headers: {replaced_data['headers']}")
    logger.info(f"Body: {replaced_data['body']}")


def demo_config():
    """演示配置管理功能"""
    logger.info("\n" + "=" * 80)
    logger.info("演示 6: 配置管理功能")
    logger.info("=" * 80)
    
    logger.info(f"\n当前环境: {settings.env}")
    logger.info(f"基础URL: {settings.base_url}")
    logger.info(f"超时时间: {settings.timeout}秒")
    logger.info(f"重试次数: {settings.retry_times}")
    logger.info(f"日志级别: {settings.log_level}")
    
    # 数据库配置
    db_config = settings.get_database_config()
    if db_config:
        logger.info(f"\n数据库配置:")
        logger.info(f"  主机: {db_config.get('host')}")
        logger.info(f"  端口: {db_config.get('port')}")
        logger.info(f"  数据库: {db_config.get('database')}")


def main():
    """主函数"""
    logger.info("=" * 80)
    logger.info("企业级接口自动化测试框架 - 功能演示")
    logger.info("=" * 80)
    
    try:
        # 演示各项功能
        demo_http_client()
        demo_assertions()
        demo_crypto()
        demo_data_helper()
        demo_variable_replacement()
        demo_config()
        
        logger.info("\n" + "=" * 80)
        logger.info("所有演示完成！")
        logger.info("=" * 80)
        logger.info("\n提示:")
        logger.info("1. 查看完整文档: README.md")
        logger.info("2. 快速开始指南: QUICKSTART.md")
        logger.info("3. 运行测试用例: python run.py")
        logger.info("4. 查看测试示例: testcases/ 目录")
        
    except Exception as e:
        logger.error(f"演示过程出错: {str(e)}", exc_info=True)


if __name__ == '__main__':
    main()
