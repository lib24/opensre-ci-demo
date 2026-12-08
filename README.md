# OpenSRE CI Demo

一个用于体验 **GitHub Actions + OpenSRE 自动排查/修复 CI 失败** 的极简 Python 示例项目（零第三方依赖）。

## 本地运行测试

```bash
python3 -m unittest discover -s tests -v
```

## 体验步骤

1. 登录 GitHub CLI（如果尚未登录）：
   ```bash
   gh auth login
   ```
2. 一键创建并推送到你自己的 GitHub 仓库：
   ```bash
   gh repo create opensre-ci-demo --public --source=. --remote=origin --push
   ```
3. 等待约 10 秒，GitHub Actions 会自动运行 CI 并触发 **失败（红灯 ✗）**。
4. 在 **OpenSRE 终端** 中输入：
   ```text
   帮我查一下 https://github.com/<你的用户名>/opensre-ci-demo 最近失败的 CI 日志，定位根因并提出修复 PR
   ```
