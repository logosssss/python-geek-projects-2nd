# Python 极客项目编程（第二版）学习工程模板

本目录用于按“项目”方式学习《Python极客项目编程 第二版》。建议你按下面节奏推进：

1. 我会按“第 N 章/项目”逐个给你：可运行代码 + `README.md`（需求、思路、运行方式、可扩展点）
2. 你把对应项目跑通后，把你遇到的报错/疑问贴给我
3. 若你的 Python 版本与某些第三方库不兼容，我会给出替代方案或建议改用 Python 3.12

## 你的环境

- 系统：Windows（PowerShell）
- Python：`python --version`（当前为 3.13.3；若遇到包不兼容，可改用 3.12）

## 一键创建虚拟环境

在工程根目录运行：

```powershell
.\scripts\setup_venv.ps1
```

然后（如后续项目需要依赖）安装依赖：

```powershell
pip install -r requirements.txt
```

## 目录结构

- `projects/`：每个项目一个子目录（如 `01_hello_world`）
- `scripts/`：通用脚本（如创建虚拟环境）

## 生成全书项目（可选）
如果你需要重新生成全书 15 章的项目文件（`app.py`/`README.md`/`requirements.txt`），可以在工程根目录运行：
```powershell
python .\scripts\generate_book_projects.py --force
```

## 项目列表（章节目录）
- `projects/01_hello_world`：额外热身项目
- `projects/01_koch_snowflake`：第 1 章
- `projects/02_flower_curve`：第 2 章
- `projects/03_conway_game_of_life`：第 3 章
- `projects/04_karplus_strong`：第 4 章
- `projects/05_boids_simulation`：第 5 章
- `projects/06_text_graphics`：第 6 章
- `projects/07_photo_mosaic`：第 7 章
- `projects/08_anaglyph_3d`：第 8 章
- `projects/09_opengl_pipeline`：第 9 章
- `projects/10_torus_game_of_life`：第 10 章
- `projects/11_volume_rendering`：第 11 章
- `projects/12_pico_karplus_strong`：第 12 章
- `projects/13_laser_music_show`：第 13 章
- `projects/14_iot_garden`：第 14 章
- `projects/15_audio_ml_toy_classifier`：第 15 章

## 如何运行指定章节
1. 安装本章依赖（只装这一章需要的包）：
```powershell
pip install -r .\projects\<chapter_dir>\requirements.txt
```

2. 运行本章代码：
```powershell
python .\projects\<chapter_dir>\app.py --help
```

3. 大多数“图像/渲染类”章节支持 `--output` 参数，默认会把结果保存到文件，避免弹窗。

