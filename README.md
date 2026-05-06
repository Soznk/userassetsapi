# UserAssetsAPI

用户资产 API 服务,提供余额查询功能。这是一个用于练习 CI/CD 流程的学习项目。

## 技术栈

- **后端框架**: FastAPI
- **数据库**: SQLite
- **CI/CD**: GitHub Actions
- **Python 版本**: 3.11+

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python scripts/init_db.py
python scripts/seed_data.py
```

### 3. 启动服务

```bash
uvicorn app.main:app --reload
```

服务将在 `http://localhost:8000` 启动。

## API 文档

启动服务后访问:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端点

### 查询用户余额

**请求:**
```
GET /api/v1/balance?userId=2000000000
```

**参数:**
- `userId`: 10位数字字符串,从 2000000000 开始

**成功响应 (200):**
```json
{
  "result": {
    "accountId": 1001,
    "balance": 1500.50,
    "giftBalance": 100.00,
    "canFetchBalance": 1,
    "frozeBalance": 200.00
  },
  "isSuccess": true,
  "errorCode": 0,
  "operationId": "68bd0ddf213880dac046c6b789d3280b"
}
```

**错误响应示例:**

用户不存在 (404):
```json
{
  "result": null,
  "isSuccess": false,
  "errorCode": 1001,
  "operationId": "",
  "message": "用户余额信息不存在: 9999999999"
}
```

禁止查询 (403):
```json
{
  "result": null,
  "isSuccess": false,
  "errorCode": 1003,
  "operationId": "",
  "message": "该账户禁止查询余额: 2000000002"
}
```

### 健康检查

```
GET /health
```

## 测试

### 运行所有测试

```bash
pytest tests/ -v
```

### 运行带覆盖率的测试

```bash
pytest tests/ --cov=app --cov-report=html
```

### 单独运行单元/集成测试

```bash
pytest tests/unit/ -v
pytest tests/integration/ -v
```

## 项目结构

```
userassetsapi/
├── app/
│   ├── api/v1/endpoints/    # API 端点
│   ├── models/              # 数据模型
│   ├── repositories/        # 数据访问层
│   ├── schemas/             # Pydantic 模型
│   ├── services/            # 业务逻辑层
│   ├── config.py            # 配置管理
│   ├── database.py          # 数据库连接
│   ├── exceptions.py        # 自定义异常
│   └── main.py              # 应用入口
├── tests/
│   ├── unit/                # 单元测试
│   ├── integration/         # 集成测试
│   └── conftest.py          # 测试配置
├── scripts/
│   ├── init_db.py           # 数据库初始化
│   └── seed_data.py         # 种子数据
├── .github/workflows/       # CI/CD 配置
├── requirements.txt         # 生产依赖
└── requirements-dev.txt     # 开发依赖
```

## CI/CD 流水线

项目使用 GitHub Actions 进行持续集成和持续部署:

### CI (持续集成)

- **触发条件**: Push 到 main 分支或创建 Pull Request
- **流水线步骤**:
  1. 代码检出
  2. Python 环境设置
  3. 依赖安装
  4. 代码质量检查
  5. 运行测试
  6. 生成覆盖率报告

查看配置: `.github/workflows/ci.yml`

### CD (持续部署)

- **触发方式**: 手动触发 (推荐) 或 CI 成功后自动触发
- **支持环境**: staging (预发布), production (生产)
- **部署流程**:
  1. 安装依赖
  2. 运行数据库迁移
  3. 部署到云平台
  4. 运行冒烟测试
  5. 发送部署通知

**手动触发步骤:**
1. 进入 GitHub Actions > CD Pipeline
2. 点击 "Run workflow"
3. 选择部署环境 (staging/production)
4. 点击运行

查看详细部署指南: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## 数据库设计

表名: `user_balances`

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键,自增 |
| accountId | Integer | 账户ID,唯一 |
| userId | String(10) | 用户ID,10位数字 |
| balance | Decimal(20,2) | 主余额 |
| giftBalance | Decimal(20,2) | 赠款余额 |
| frozeBalance | Decimal(20,2) | 冻结余额 |
| canFetchBalance | Integer | 是否可查询 (0/1) |
| createdAt | DateTime | 创建时间 |
| updatedAt | DateTime | 更新时间 |

## 开发指南

### 添加新依赖

1. 编辑 `requirements.txt` 或 `requirements-dev.txt`
2. 运行 `pip install -r requirements.txt`

### 代码规范

- 所有字段使用驼峰命名 (camelCase)
- userId 必须为10位数字,从 2000000000 开始
- API 响应格式统一包含: result, isSuccess, errorCode, operationId

## 许可证

MIT
