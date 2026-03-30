# 项目 12：树莓派 Pico：Karplus-Strong（固定点风格）

        本项目是《Python极客项目编程（第2版）》对应章节的可运行近似实现（用于练习与理解核心思路）。

        ## 依赖
        - 最小依赖：（标准库，无需第三方）

        ## 需求
        实现并运行本章节主题的一个可执行示例。

        ## 核心思路
        - 延迟线生成与固定点量化模拟
- 输出 WAV 与 CSV（可选）
- 支持频率/持续时间/量化位数

        ## 运行方式
        1. 先创建虚拟环境（工程根目录执行）：
        ```powershell
        .\scripts\setup_venv.ps1
        ```

        2. 安装本章依赖：
        ```powershell
        pip install -r .\projects\12_pico_karplus_strong\requirements.txt
        ```

        3. 运行本章项目：
        ```powershell
        python .\projects\12_pico_karplus_strong\app.py --output "output.wav"
        ```

        ## 可扩展点
        - 把当前实现封装成类/模块，并加入单元测试
        - 为关键参数（步数/分辨率/采样策略）增加更丰富的命令行选项
        - 针对输出结果做动画或进一步分析（例如导出 CSV、统计指标等）

        ## 常见问题
        - 如果你在 Windows 上遇到第三方库兼容问题：尝试使用 Python 3.12（根目录 README 已说明）
        - 图像类章节默认走 `--output` 保存到文件，避免需要 GUI
