"""
测试执行脚本
提供命令行方式执行测试用例
"""
import os
import sys
import argparse
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

import pytest
from utils.logger import logger


def run_tests(args):
    """
    执行测试用例
    :param args: 命令行参数
    """
    # 构建pytest参数
    pytest_args = [
        '-v',
        '-s',
        '--tb=short',
        '--alluredir=reports/allure-results',
        '--clean-alluredir'
    ]
    
    # 指定环境
    if args.env:
        os.environ['TEST_ENV'] = args.env
        logger.info(f"使用测试环境: {args.env}")
    
    # 指定测试模块
    if args.module:
        pytest_args.append(f'testcases/test_{args.module}.py')
        logger.info(f"执行测试模块: test_{args.module}.py")
    else:
        pytest_args.append('testcases/')
    
    # 指定标记
    if args.marker:
        pytest_args.append(f'-m {args.marker}')
        logger.info(f"执行标记用例: {args.marker}")
    
    # 生成HTML报告
    if args.html:
        html_report = f'reports/html_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.html'
        pytest_args.extend(['--html', html_report, '--self-contained-html'])
        logger.info(f"生成HTML报告: {html_report}")
    
    # 失败重试
    if args.reruns:
        pytest_args.extend(['--reruns', str(args.reruns)])
        logger.info(f"失败重试次数: {args.reruns}")
    
    # 并行执行
    if args.workers:
        pytest_args.extend(['-n', str(args.workers)])
        logger.info(f"并行执行worker数: {args.workers}")
    
    # 执行测试
    logger.info("=" * 80)
    logger.info("开始执行测试...")
    logger.info("=" * 80)
    
    exit_code = pytest.main(pytest_args)
    
    # 生成Allure报告
    if args.allure:
        logger.info("=" * 80)
        logger.info("生成Allure报告...")
        os.system('allure generate reports/allure-results -o reports/allure-report --clean')
        logger.info("Allure报告已生成: reports/allure-report/index.html")
        
        # 自动打开报告
        if args.open:
            logger.info("打开Allure报告...")
            os.system('allure open reports/allure-report')
    
    logger.info("=" * 80)
    logger.info(f"测试执行完成，退出码: {exit_code}")
    logger.info("=" * 80)
    
    return exit_code


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='接口自动化测试执行脚本')
    
    parser.add_argument(
        '-e', '--env',
        choices=['dev', 'test', 'prod'],
        help='指定测试环境 (dev/test/prod)'
    )
    
    parser.add_argument(
        '-m', '--module',
        choices=['login', 'user', 'upload'],
        help='指定测试模块 (login/user/upload)'
    )
    
    parser.add_argument(
        '-k', '--marker',
        help='指定pytest标记，如smoke、login、user等'
    )
    
    parser.add_argument(
        '--html',
        action='store_true',
        help='生成HTML测试报告'
    )
    
    parser.add_argument(
        '--allure',
        action='store_true',
        help='生成Allure测试报告'
    )
    
    parser.add_argument(
        '--open',
        action='store_true',
        help='生成报告后自动打开（需配合--allure使用）'
    )
    
    parser.add_argument(
        '--reruns',
        type=int,
        default=0,
        help='失败用例重试次数'
    )
    
    parser.add_argument(
        '-n', '--workers',
        type=int,
        help='并行执行的worker数量'
    )
    
    args = parser.parse_args()
    
    # 执行测试
    exit_code = run_tests(args)
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
