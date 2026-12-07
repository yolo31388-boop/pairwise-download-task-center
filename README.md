# pairwise-download-task-center

## 领域

应用开发

## 主题

下载管理与断点续传

## 说明

进度按字节、续传按分片、失败按独立。

## 目录

- `web/__init__.py`
- `web/downloadmgr.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_downloadmgr.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
