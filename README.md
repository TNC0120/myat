# 企业级接口自动化测试框架

基于 Python + Pytest + Allure 的企业级接口自动化测试框架，采用 PO 模式 + 数据驱动 + 关键字驱动的混合设计。

## 框架特性

- ✅ **分层架构**：配置层、核心层、用例层、数据层、报告层、工具层清晰分离
- ✅ **数据驱动**：YAML 格式管理测试数据，支持参数化和变量替换
- ✅ **请求封装**：支持 GET/POST/PUT/DELETE，兼容 JSON/表单/文件上传
- ✅ **通用断言**：状态码、JSON 字段、数据类型、响应时间等多维度验证
- ✅ **用例管理**：支持标记、跳过、重试、依赖关系
- ✅ **多环境支持**：dev/test/prod 环境快速切换
- ✅ **精美报告**：HTML 报告 + Allure 报告双重保障
- ✅ **日志系统**：分级日志，完整记录请求/响应详情
- ✅ **数据库支持**：MySQL/Redis 数据校验
- ✅ **加密解密**：MD5/AES 等加密算法支持
- ✅ **CI/CD 集成**：支持 Jenkins/GitLab CI 集成

## 目录结构

```
AItest/
├── config/                 # 配置层
│   ├── __init__.py
│   ├── config.yaml        # 环境配置文件
│   └── settings.py        # 配置管理类
├── core/                   # 核心层
│   ├── __init__.py
│   ├── http_client.py     # HTTP 请求封装
│   └── assertions.py      # 通用断言类
├── utils/                  # 工具层
│   ├── __init__.py
│   ├── logger.py          # 日志工具
│   ├── db_helper.py       # 数据库工具
│   ├── crypto_helper.py   # 加密解密工具
│   ├── file_helper.py     # 文件处理工具
│   └── data_helper.py     # 数据处理工具
├── testcases/             # 用例层
│   ├── __init__.py
│   ├── base_test.py       # 基础测试类
│   ├── test_login.py      # 登录接口测试
│   ├── test_user.py       # 用户接口测试
│   └── test_upload.py     # 文件上传测试
├── data/                   # 数据层
│   ├── test_data/         # 测试数据目录
│   │   ├── login_cases.yaml
│   │   ├── user_cases.yaml
│   │   └── upload_cases.yaml
│   └── test_files/        # 测试文件目录
│       ├── test_image.jpg
│       ├── test_document.pdf
│       └── large_file.zip
├── reports/                # 报告层
│   ├── logs/              # 日志文件
│   ├── allure-results/    # Allure 原始数据
│   └── allure-report/     # Allure HTML 报告
├── pytest.ini             # pytest 配置文件
├── conftest.py            # pytest 全局配置
├── run.py                 # 测试执行脚本
├── requirements.txt       # 依赖包列表
└── README.md              # 项目说明文档
```

## 快速开始

### 1. 环境安装

```bash
# 克隆项目或解压到本地
cd D:/Fangwenli/autotest/AItest

# 安装依赖
pip install -r requirements.txt

# 安装 Allure（可选，用于生成精美报告）
# Windows: 下载 https://github.com/allure-framework/allure2/releases
# 解压后配置环境变量
```

### 2. 配置环境

编辑 `config/config.yaml` 文件，修改测试环境配置：

```yaml
# 选择默认环境
default_env: test

# 环境配置
environments:
  dev:
    base_url: http://dev.example.com
  test:
    base_url: http://test.example.com
  prod:
    base_url: http://prod.example.com
```

### 3. 执行测试

#### 方式一：使用 run.py 脚本（推荐）

```bash
# 执行所有测试用例
python run.py

# 指定环境执行
python run.py -e test

# 执行指定模块
python run.py -m login

# 执行指定标记的用例
python run.py -k smoke

# 生成 HTML 报告
python run.py --html

# 生成 Allure 报告并自动打开
python run.py --allure --open

# 失败重试
python run.py --reruns 2

# 并行执行
python run.py -n 4

# 组合使用
python run.py -e test -k smoke --allure --open
```

#### 方式二：直接使用 pytest

```bash
# 执行所有测试
pytest

# 执行指定文件
pytest testcases/test_login.py

# 执行指定标记
pytest -m smoke

# 生成 Allure 报告
pytest --alluredir=reports/allure-results
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

### 4. 查看报告

- **日志文件**：`reports/logs/test_YYYYMMDD.log`
- **HTML 报告**：`reports/html_report_*.html`
- **Allure 报告**：`reports/allure-report/index.html`

## 测试用例示例

### 示例 1：登录接口测试

数据文件：`data/test_data/login_cases.yaml`

```yaml
test_cases:
  - case_id: login_001
    case_name: 正常登录
    request:
      method: POST
      url: /api/v1/auth/login
      json:
        username: admin
        password: admin123
    validate:
      - type: status_code
        expected: 200
      - type: json_value
        json_path: code
        expected: 0
    extract:
      - name: token
        json_path: data.token
```

测试代码：`testcases/test_login.py`

```python
@pytest.mark.smoke
def test_login_success(self):
    """测试正常登录"""
    case = [c for c in self.test_data if c['case_id'] == 'login_001'][0]
    self.run_test_case(case)
```

### 示例 2：用户管理测试

支持变量提取和依赖关系：

```yaml
- case_id: user_002
  case_name: 创建用户
  dependencies:
    - login_001  # 依赖登录用例
  setup:
    - action: set_variable
      name: test_username
      value_type: random_name
  request:
    method: POST
    url: /api/v1/users
    headers:
      Authorization: Bearer ${token}  # 使用登录返回的token
    json:
      username: ${test_username}      # 使用随机生成的用户名
  extract:
    - name: user_id
      json_path: data.user_id
```

### 示例 3：文件上传测试

```yaml
- case_id: upload_001
  case_name: 上传图片文件
  request:
    method: POST
    url: /api/v1/file/upload
    headers:
      Authorization: Bearer ${token}
    files:
      file: test_image.jpg  # 自动从 data/test_files/ 读取
    data:
      file_type: image
```

## 框架扩展

### 1. 新增测试接口

#### 步骤 1：创建测试数据文件

在 `data/test_data/` 目录创建 YAML 文件，如 `order_cases.yaml`：

```yaml
test_cases:
  - case_id: order_001
    case_name: 创建订单
    request:
      method: POST
      url: /api/v1/orders
      json:
        product_id: 123
        quantity: 2
    validate:
      - type: status_code
        expected: 200
```

#### 步骤 2：创建测试用例文件

在 `testcases/` 目录创建 `test_order.py`：

```python
import pytest
import allure
from testcases.base_test import BaseTest

@allure.feature("订单管理")
class TestOrder(BaseTest):
    
    @classmethod
    def setup_class(cls):
        super().setup_class()
        cls.test_data = cls().load_test_data('order_cases.yaml')
    
    @pytest.mark.order
    def test_create_order(self):
        case = [c for c in self.test_data if c['case_id'] == 'order_001'][0]
        self.run_test_case(case)
```

#### 步骤 3：执行测试

```bash
python run.py -m order
```

### 2. 新增测试环境

编辑 `config/config.yaml`，添加新环境：

```yaml
environments:
  uat:
    base_url: http://uat.example.com
    database:
      host: uat-db.example.com
```

使用新环境：

```bash
python run.py -e uat
```

### 3. 自定义断言

在 `core/assertions.py` 中添加新的断言方法：

```python
def assert_custom_rule(self, response, rule):
    """自定义断言规则"""
    # 实现自定义逻辑
    pass
```

在测试数据中使用：

```yaml
validate:
  - type: custom_rule
    rule: your_custom_logic
```

### 4. 扩展工具类

在 `utils/` 目录添加新的工具类，如 `excel_helper.py`：

```python
class ExcelHelper:
    """Excel 数据处理工具"""
    
    @staticmethod
    def read_excel(file_path):
        """读取 Excel 文件"""
        pass
```

### 5. 集成 CI/CD

#### Jenkins 集成示例

```groovy
pipeline {
    agent any
    stages {
        stage('拉取代码') {
            steps {
                git 'your-repo-url'
            }
        }
        stage('安装依赖') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('执行测试') {
            steps {
                sh 'python run.py -e test --allure'
            }
        }
        stage('生成报告') {
            steps {
                allure includeProperties: false,
                       jdk: '',
                       results: [[path: 'reports/allure-results']]
            }
        }
    }
}
```

## 核心功能说明

### 1. 变量替换

支持在 YAML 数据中使用变量：

```yaml
request:
  headers:
    Authorization: Bearer ${token}  # 使用提取的变量
  json:
    username: ${test_username}      # 使用设置的变量
```

### 2. 数据提取

从响应中提取数据供后续用例使用：

```yaml
extract:
  - name: user_id
    json_path: data.user_id  # 使用 JMESPath 语法
```

### 3. 用例依赖

确保用例按依赖顺序执行：

```yaml
dependencies:
  - login_001  # 先执行登录用例
```

### 4. 随机数据生成

```yaml
setup:
  - action: set_variable
    name: test_email
    value_type: random_email  # 生成随机邮箱
```

支持的类型：
- `random_name`: 随机姓名
- `random_email`: 随机邮箱
- `random_phone`: 随机手机号
- `md5`: MD5 加密

### 5. 数据库校验

在测试用例中添加数据库验证：

```python
from utils.db_helper import mysql_helper

def test_with_db_check(self):
    # 执行接口请求
    response = self.execute_request(...)
    
    # 数据库校验
    result = mysql_helper.query("SELECT * FROM users WHERE id=%s", (user_id,))
    assert result[0]['status'] == 'active'
```

## 常见问题

### 1. 依赖安装失败

```bash
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. Allure 报告无法生成

确保已正确安装 Allure 命令行工具，并配置到系统环境变量。

### 3. 文件上传失败

确保测试文件存在于 `data/test_files/` 目录中。

### 4. 数据库连接失败

检查 `config/config.yaml` 中的数据库配置是否正确。

## 性能测试扩展

框架预留了性能测试接口，可扩展支持：

```python
# utils/performance_helper.py
class PerformanceHelper:
    """性能测试工具"""
    
    @staticmethod
    def stress_test(url, concurrent_users, duration):
        """压力测试"""
        pass
```

## 接口 Mock 扩展

可集成 Mock 服务器用于接口隔离测试：

```python
# utils/mock_helper.py
class MockHelper:
    """Mock 工具"""
    
    @staticmethod
    def setup_mock_server():
        """启动 Mock 服务"""
        pass
```

## 技术栈

- **Python 3.8+**
- **Pytest 7.0+**: 测试框架
- **Requests**: HTTP 请求库
- **Allure**: 测试报告
- **PyYAML**: YAML 数据解析
- **JMESPath**: JSON 数据提取
- **PyMySQL**: MySQL 数据库
- **Redis**: Redis 数据库
- **PyCryptodome**: 加密解密

## 贡献指南

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 联系方式

如有问题，请通过 Issue 反馈。
