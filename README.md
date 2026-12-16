# OpenHDS 中文版 · OWON HDS 手持示波器与万用表

**简体中文** · [English](README.en.md) · [中文文档目录](docs/README.md) · [反馈问题](https://github.com/Nemesis91211/OpenHDS/issues)

> **项目出处**　本仓库由 [Nemesis91211](https://github.com/Nemesis91211) 基于原作者 [FromAtotheZ 的 OpenHDS](https://github.com/FromAtotheZ/OpenHDS) 二次开发，起点为 [e86a822](https://github.com/FromAtotheZ/OpenHDS/commit/e86a8224dc5b76ecf09d6cc5b2d2df1a4b27b1d8)。感谢原作者和贡献者提供固件扩展、电脑上位机、工具及研究资料。

OpenHDS 为 OWON HDS200 / HDS300 系列部分机型增加测量、解码和显示功能。本仓库主要面向 **HDS272S_1 V11.1.2**，增加仪器中英文切换、中文字库和 Windows 上位机内置安装功能。各机型的兼容性请按具体固件版本核对。

| 万用表读数与趋势 | 传感器与限值报警 | 上位机万用表 |
|---|---|---|
| ![仪器显示读数和趋势](docs/img/scope_meter.png) | ![传感器换算与报警](docs/img/scope_meter_sensor.png) | ![电脑端万用表](docs/img/app_meter.png) |

图为上游项目的界面示例。已安装双语补丁的仪器可短按 **System**，选中第一行 **语言 / Language**，用左右键切换简体中文或 English，设置随仪器配置保存。

## 从哪里开始

| 你想做什么 | 先看这里 |
|---|---|
| 不接仪器，先体验软件 | [用模拟仪器启动上位机](desktop/README.md) |
| 使用万用表、记录趋势、配置报警 | [按键和测量说明](docs/USING.md) |
| 核对型号、制作双语安装包 | [型号表](release/models.md) · [安装说明](release/INSTALL.md) · [备份与恢复](docs/RECOVERY.md) |
| 解码总线或读取测量值 | [协议解码](docs/DECODING.md) · [USB 命令](docs/SCPI.md) |
| 修改固件、界面或字库 | [开发环境](docs/SETUP.md) · [源码与测试](docs/CONTINUING.md) · [研究资料](analysis/README.md) |

## 主要功能

- **万用表**　查看最小值、平均值、最大值和趋势，记录测量日志。支持热电偶、铂电阻、电流钳、4–20 mA 电流环、限值报警和高压提醒。
- **示波器**　查看 FFT 频谱，带信号源的适配机型还可进行扫频并绘制波特图。
- **协议解码**　支持 DMX512 / RDM、UART / RS-485、LIN、I²C、SPI、CAN、WS2812、NEC 红外和 Modbus RTU。
- **显示与控制**　列表菜单、屏幕数字键盘和[自定义配色](themes/README.md)。上位机可查看仪器画面、远程按键、分析采集数据和更新固件。

## 安装前先确认版本

> **同为 HDS272S，V8 与 V11.1.2 的补丁不可混用。** 本仓库的[中英文补丁](release/patches/HDS272S-V11.1.2-bilingual.hdspatch)只适用于匹配的 HDS272S_1 V11.1.2 原厂文件。`.hdspatch` 不能直接刷入仪器。校验失败请停止操作。

<a id="disclaimer"></a>

固件更新可能导致设备无法启动或测量异常。请先备份并阅读[恢复说明](docs/RECOVERY.md)，自行评估风险。仪器显示的高压提醒不能替代原厂安全操作要求。仓库不提供 OWON 原厂固件或完整升级包。

<a id="screen-memory-full-or-strips"></a>

屏幕内存有整屏（Full）和分条（Strips）两种模式。部分解码功能需要分条模式，具体限制见[英文说明](README.en.md#screen-memory-full-or-strips)。

## 参与开发

```powershell
git clone https://github.com/Nemesis91211/OpenHDS.git
cd OpenHDS
py -3.12 fw/test/run_tests.py
```

主机测试需要 GCC。没有仪器也能从[模拟上位机](desktop/README.md)入手。提交前请阅读[贡献指南](CONTRIBUTING.md)。涉及设备损坏或校准异常的问题按[安全说明](SECURITY.md)私下报告。

## 版权与致谢

保留原作者 **Copyright (c) 2026 FromAtotheZ** 和 [MIT 许可证](LICENSE)。OWON 原厂固件的权利归原权利人所有。文泉驿点阵宋体子集遵循[字体许可及嵌入例外](tools/fonts/wenquanyi-12-NOTICE.md)。上游项目还参考了 [OpenOSC](https://github.com/bve/OpenOSC) 的功能设计。
