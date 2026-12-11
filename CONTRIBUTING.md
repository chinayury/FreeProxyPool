# 参与贡献

感谢你关注 FreeProxyPool。本项目欢迎缺陷反馈、文档改进、采集源适配、测试补强和 SDK 集成。

## 开发环境

- Python 3.12 或更高版本
- Redis 7（运行集成测试或完整服务时需要）
- Docker / Docker Compose（容器化验证）

```bash
git clone https://github.com/chinayury/FreeProxyPool.git
cd FreeProxyPool
python -m pip install -e ".[dev]"
python -m freeproxypool selftest
```

离线自检使用内存 Redis，不需要提前启动数据库。

## 本地运行

最简调试方式：

```bash
python -m freeproxypool all
```

也可以分别启动 `collector`、`validator`、`scheduler` 和 `server`。完整部署方式见 [环境部署教程](docs/02-环境部署教程.md)。

## 提交前检查

```bash
python -m compileall -q src
python -m freeproxypool selftest
python -m pip_audit -r requirements.txt --strict
git diff --check
```

修改 README 或文档时，请同时检查链接、图片路径和版本约束。

## 新增采集源

采集源位于 `src/freeproxypool/fetcher/sources/`。请遵循现有声明式注册方式，并覆盖：

- 正常返回与空结果；
- 网络超时、非 2xx 响应与格式错误；
- 内网地址、保留地址和非法代理地址过滤；
- 单源熔断与恢复行为。

不要提交真实凭据、测试机地址、本地绝对路径或运行日志。

## 提交信息

使用 Conventional Commits：

- `fix:` 缺陷修复
- `feat:` 新功能
- `docs:` 文档改进
- `test:` 测试补充
- `ci:` 持续集成调整
- `refactor:` 不改变行为的重构

提交信息只描述技术变更本身，保持简洁、英文、可搜索。

## Issue 与 Pull Request

- 提交 Issue 前请搜索是否已存在相同问题。
- 缺陷报告请附复现步骤、预期结果、实际结果和脱敏日志。
- Pull Request 请说明改动范围、影响模块与验证结果。
- 涉及安全问题时，请遵循 [SECURITY.md](SECURITY.md)，不要公开敏感细节。

## 许可证

提交即表示你同意以本项目的 [AGPL-3.0-or-later](LICENSE) 许可证发布你的贡献。
