# 项目 01：命令行问候器

本项目主要用于热身：练习

- `argparse` 做命令行参数解析
- 标准库（`datetime`、`textwrap`）组织输出
- 以“项目目录”为单位编写可运行代码

## 需求

实现一个命令行程序 `app.py`，支持：

- `--name`：问候对象名字（默认 `Geek`）
- `--times`：输出次数（默认 `1`，最小 `1`）
- `--upper`：是否把输出转成大写

## 运行方式

1. 先创建虚拟环境（工程根目录执行）：

```powershell
.\scripts\setup_venv.ps1
```

2. 运行项目：

```powershell
python .\projects\01_hello_world\app.py --name Alice --times 3
python .\projects\01_hello_world\app.py --upper
```

## 可扩展点

- 让程序支持读取文件（例如从 `names.txt` 批量生成问候）
- 加入 `--emoji` 选项并处理默认值
- 把输出改成更结构化的日志格式（JSON）

