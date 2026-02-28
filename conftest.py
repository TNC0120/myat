"""
pytest全局配置文件
提供fixtures、hooks等全局配置
"""
import pytest
import sys
import os
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

from utils.logger import logger
from config.settings import settings


def pytest_configure(config):
    """
    pytest初始化配置
    在所有测试开始前执行一次
    """
    logger.info("=" * 80)
    logger.info(f"测试环境: {settings.env}")
    logger.info(f"基础URL: {settings.base_url}")
    logger.info(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 80)


def pytest_collection_modifyitems(session, config, items):
    """
    修改测试用例集合
    用于添加中文用例名称等
    """
    for item in items:
        # 添加中文显示
        item._nodeid = item.nodeid.encode('utf-8').decode('unicode_escape')


@pytest.fixture(scope='session', autouse=True)
def setup_and_teardown():
    """
    全局前置和后置操作
    scope='session'表示在整个测试会话中只执行一次
    """
    # 前置操作
    logger.info("========== 测试会话开始 ==========")
    
    yield
    
    # 后置操作
    logger.info("========== 测试会话结束 ==========")


@pytest.fixture(scope='function')
def test_case_logger(request):
    """
    用例级别日志记录
    记录每个测试用例的开始和结束
    """
    test_name = request.node.name
    logger.info(f">>>>>> 开始执行: {test_name}")
    
    yield
    
    logger.info(f"<<<<<< 执行完成: {test_name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    获取测试结果
    用于在测试失败时记录详细信息
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == 'call':
        if report.failed:
            logger.error(f"测试失败: {item.name}")
            logger.error(f"失败原因: {report.longreprtext}")
        elif report.passed:
            logger.info(f"测试通过: {item.name}")


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """
    测试结束后的摘要信息
    """
    logger.info("=" * 80)
    logger.info("测试执行摘要:")
    logger.info(f"总计: {len(terminalreporter.stats.get('', []))}")
    logger.info(f"通过: {len(terminalreporter.stats.get('passed', []))}")
    logger.info(f"失败: {len(terminalreporter.stats.get('failed', []))}")
    logger.info(f"跳过: {len(terminalreporter.stats.get('skipped', []))}")
    logger.info(f"结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 80)
