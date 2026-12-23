# pm-flake8-checker

PlayetMgr backend 家规（PM 规则）的 flake8 插件。规则零配置，行为由测试钉死。

## 规则

| Code | 规则 |
|------|------|
| PM101 | FastAPI Route 必须有非空 `operation_id` 和 docstring（fastapi-mcp 用它们生成 MCP 工具） |
| PM102 | 接口数据类型用 dataclass，禁止继承 pydantic BaseModel |
| PM103 | `_Session` 只能在 `app/data/model/` 内使用（事务边界归 Model layer） |
| PM302 | 日志与异常消息必须是英文（不含中文） |

## 安装

```bash
uv add --dev pm-flake8-checker
# 或 pip install pm-flake8-checker
```

`.flake8`：

```ini
[flake8]
select = PM
exclude = __pycache__,*_grpc.py,*_pb2.py
```

## 开发

```bash
uv sync
uv run pytest
```

## 发布

版本号来自 git tag：推送 `vX.Y.Z` tag 触发 GitHub Actions 构建 sdist/wheel，并通过 Trusted Publishing（OIDC）发布到 PyPI。tag 必须匹配 `v\d+\.\d+\.\d+`。

一次性配置：

1. PyPI 上创建项目 `pm-flake8-checker`，添加 pending publisher（workflow=`ci.yml`，environment=`pypi`）
2. GitHub 仓库创建 environment `pypi`

## License

MIT
