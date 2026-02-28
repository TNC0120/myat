# 快速启动指南

本指南帮助您在 5 分钟内快速运行测试框架。

## 前置条件

- Python 3.8 或更高版本
- pip 包管理器

## 安装步骤

### 1. 进入项目目录

```bash
cd D:/Fangwenli/autotest/AItest
```

### 2. 安装依赖包

```bash
# 方式一：使用默认源
pip install -r requirements.txt

# 方式二：使用国内镜像（推荐，速度更快）
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 3. 验证安装

```bash
# 检查 pytest 是否安装成功
pytest --version

# 检查 Python 版本
python --version
```

## 快速运行

### 运行示例测试（无需真实接口）

框架已包含示例测试数据，您可以直接运行查看效果：

```bash
# 运行所有测试用例
python run.py

# 只运行登录测试
python run.py -m login

# 只运行冒烟测试用例
python run.py -k smoke
```

### 查看测试报告

执行完成后，可以查看以下报告：

1. **控制台输出**：直接在命令行查看测试结果
2. **日志文件**：`reports/logs/test_YYYYMMDD.log`
3. **HTML 报告**：
   ```bash
   # 生成 HTML 报告
   python run.py --html
   # 报告位置：reports/html_report_*.html
   ```

## 配置您的接口

### 1. 修改基础 URL

编辑 `config/config.yaml` 文件：

```yaml
environments:
  test:
    base_url: http://your-api-server.com  # 改为你的接口地址
```

### 2. 添加您的测试用例

在 `data/test_data/` 目录创建 YAML 文件：

```yaml
# 示例：data/test_data/my_api_cases.yaml
test_cases:
  - case_id: api_001
    case_name: 测试我的接口
    request:
      method: GET
      url: /api/v1/your-endpoint
    validate:
      - type: status_code
        expected: 200
```

### 3. 创建测试文件

在 `testcases/` 目录创建测试文件：

```python
# testcases/test_my_api.py
import pytest
from testcases.base_test import BaseTest

class TestMyAPI(BaseTest):
    
    @classmethod
    def setup_class(cls):
        super().setup_class()
        cls.test_data = cls().load_test_data('my_api_cases.yaml')
    
    def test_my_api(self):
        case = self.test_data[0]
        self.run_test_case(case)
```

### 4. 运行您的测试

```bash
python run.py -m my_api
```

## 常用命令

```bash
# 执行所有测试
python run.py

# 指定环境（dev/test/prod）
python run.py -e test

# 执行指定模块
python run.py -m login

# 执行指定标记的用例
python run.py -k smoke

# 生成 HTML 报告
python run.py --html

# 失败重试 2 次
python run.py --reruns 2

# 并行执行（4 个进程）
python run.py -n 4

# 组合使用
python run.py -e test -k smoke --html
```

## Allure 报告（可选）

如需生成更精美的 Allure 报告：

### 1. 安装 Allure

**Windows：**
1. 下载：https://github.com/allure-framework/allure2/releases
2. 解压到任意目录（如：`C:\allure`）
3. 添加到环境变量：`C:\allure\bin`

**验证安装：**
```bash
allure --version
```

### 2. 生成并查看报告

```bash
# 生成 Allure 报告并自动打开
python run.py --allure --open
```

## 目录说明

```
AItest/
├── config/              # 配置文件（修改环境配置）
├── testcases/           # 测试用例（添加新测试）
├── data/
│   └── test_data/      # 测试数据（添加测试数据）
├── reports/            # 测试报告（查看结果）
└── run.py              # 运行脚本（执行测试）
```

## 下一步

- 阅读完整文档：[README.md](README.md)
- 查看测试用例示例：`testcases/test_login.py`
- 查看测试数据示例：`data/test_data/login_cases.yaml`
- 学习框架扩展：参考 README.md 的"框架扩展"章节

## 常见问题

**Q: 依赖安装失败？**
```bash
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**Q: 没有真实接口可以测试？**
- 框架包含示例测试数据，可直接运行查看效果
- 您可以使用公共 API（如 JSONPlaceholder）进行测试

**Q: 如何查看详细日志？**
```bash
# 日志文件位置
reports/logs/test_YYYYMMDD.log
```

## 技术支持

如遇问题，请查看：
1. [README.md](README.md) - 完整文档
2. [GitHub Issues](链接到您的仓库) - 提交问题
3. 日志文件：`reports/logs/` - 查看详细错误信息

---

祝测试愉快！🎉
