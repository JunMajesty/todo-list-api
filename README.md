# todo-list-api

基于真实开源项目 [`CloudBytes-Academy/todo-api-fastapi`](https://github.com/CloudBytes-Academy/todo-api-fastapi) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：CloudBytes Academy
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游用内存字典存储待办，进程重启后数据全部丢失，也没有自动化测试。

具体改动：把内存字典替换为 SQLite 持久化存储，加入主键索引、服务端分页、总数端点与真实集成测试；压测对比全表读取与分页读取。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
