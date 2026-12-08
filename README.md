# pairwise-rewrite-style-guard

## 领域

应用开发

## 主题

文案改写风格约束与事实保持

## 说明

实体按白名单、事实按校验、字数按预算。

## 目录

- `ai/__init__.py`
- `ai/rewrite.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_rewrite.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
