# 部署指南

## CD 流水线说明

CD (持续部署) 流水线已配置为**手动触发**,确保部署安全。

### 触发方式

1. **自动触发**: CI 流水线成功后可自动触发 (当前已禁用)
2. **手动触发**: 在 GitHub Actions 页面手动运行 (推荐)

### 手动触发步骤

1. 进入 GitHub 仓库的 **Actions** 标签页
2. 选择 **CD Pipeline** 工作流
3. 点击 **Run workflow** 按钮
4. 选择部署环境:
   - `staging` (预发布环境)
   - `production` (生产环境)
5. (可选) 输入版本号标签
6. 点击 **Run workflow** 开始部署

## 云平台部署选项

### 选项 1: Railway (推荐,最简单)

Railway 提供免费的容器托管服务,非常适合学习项目。

**部署步骤:**

1. 注册 [Railway](https://railway.app/)
2. 创建新项目,连接 GitHub 仓库
3. Railway 会自动检测 Dockerfile 并部署
4. 获取部署 URL 并更新到 secrets

**GitHub Secrets 配置:**
```
RAILWAY_TOKEN=your_railway_token
```

**修改 cd.yml 中的部署命令:**
```yaml
- name: Deploy to Railway
  run: |
    npm install -g @railway/cli
    railway up --detach
  env:
    RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}
```

---

### 选项 2: Render

Render 提供免费 Web 服务托管。

**部署步骤:**

1. 注册 [Render](https://render.com/)
2. 创建新的 Web Service
3. 连接 GitHub 仓库
4. 配置构建命令和启动命令
5. 获取 Deploy Hook URL

**GitHub Secrets 配置:**
```
RENDER_DEPLOY_HOOK=https://api.render.com/deploy/srv-xxx?key=yyy
```

**修改 cd.yml 中的部署命令:**
```yaml
- name: Deploy to Render
  run: |
    curl -X POST ${{ secrets.RENDER_DEPLOY_HOOK }}
```

---

### 选项 3: Vercel

Vercel 主要面向前端,但也支持 Python API。

**部署步骤:**

1. 安装 Vercel CLI: `npm i -g vercel`
2. 登录: `vercel login`
3. 初始化项目: `vercel`
4. 获取 Token 和项目 ID

**GitHub Secrets 配置:**
```
VERCEL_TOKEN=your_vercel_token
VERCEL_ORG_ID=your_org_id
VERCEL_PROJECT_ID=your_project_id
```

**修改 cd.yml 中的部署命令:**
```yaml
- name: Deploy to Vercel
  run: |
    npm i -g vercel
    vercel --prod --token=${{ secrets.VERCEL_TOKEN }}
```

---

### 选项 4: Docker + 云服务器

如果你有云服务器 (如 AWS EC2, DigitalOcean, 阿里云等),可以使用 Docker 部署。

**本地构建和推送 Docker 镜像:**

```bash
# 构建镜像
docker build -t your-username/userassetsapi:latest .

# 推送到 Docker Hub
docker push your-username/userassetsapi:latest
```

**在服务器上部署:**

```bash
# SSH 到服务器
ssh user@your-server

# 拉取并运行镜像
docker pull your-username/userassetsapi:latest
docker run -d -p 8000:8000 \
  --name userassetsapi \
  -e DATABASE_URL=sqlite:///./userassets.db \
  your-username/userassetsapi:latest
```

---

## 环境变量配置

无论选择哪个平台,都需要配置以下环境变量:

| 变量名 | 说明 | 示例值 |
|--------|------|--------|
| `DATABASE_URL` | 数据库连接字符串 | `sqlite:///./userassets.db` |
| `ENVIRONMENT` | 运行环境 | `production` |
| `DEBUG` | 调试模式 | `false` |

### 在 GitHub Secrets 中配置

1. 进入仓库的 **Settings** > **Secrets and variables** > **Actions**
2. 点击 **New repository secret**
3. 添加所需的密钥

---

## 部署验证

部署完成后,CD 流水线会自动运行冒烟测试:

1. **健康检查**: `GET /health`
2. **API 测试**: `GET /api/v1/balance?userId=2000000000`

你也可以手动验证:

```bash
# 测试健康检查
curl https://your-app-url.com/health

# 测试余额查询
curl "https://your-app-url.com/api/v1/balance?userId=2000000000"
```

---

## 回滚策略

如果部署出现问题,可以快速回滚:

### 方法 1: GitHub Actions 重新部署旧版本

```bash
git checkout <previous-commit-hash>
git push origin main --force
```

### 方法 2: 云平台自带回滚功能

- **Railway**: 在 Dashboard 中选择之前的部署版本
- **Render**: 在 Deployments 页面点击 Rollback
- **Vercel**: 在 Deployments 页面选择之前的部署

---

## 监控和日志

### 查看应用日志

- **Railway**: Dashboard > Logs
- **Render**: Dashboard > Logs 标签页
- **Vercel**: Dashboard > Functions > View logs
- **Docker**: `docker logs -f userassetsapi`

### 性能监控

建议集成以下监控工具:

- **Sentry**: 错误追踪
- **Datadog**: 性能监控
- **UptimeRobot**: 可用性监控

---

## 常见问题

### Q: 部署后数据库数据丢失?

A: 确保持久化存储已配置:
- Railway: 添加 PostgreSQL 或 SQLite 持久卷
- Render: 使用 Disk 功能
- Docker: 挂载 volume: `-v ./data:/app/data`

### Q: 部署失败,提示依赖安装错误?

A: 检查 `requirements.txt` 是否完整,并确保 Python 版本兼容。

### Q: API 响应很慢?

A: 检查:
1. 服务器地理位置
2. 数据库查询性能
3. 考虑添加缓存层 (Redis)

---

## 下一步优化

1. **添加数据库迁移**: 使用 Alembic 管理数据库 schema 变更
2. **配置 HTTPS**: 大多数云平台自动提供
3. **添加域名**: 配置自定义域名
4. **设置自动备份**: 定期备份数据库
5. **配置告警**: 部署失败时发送通知
