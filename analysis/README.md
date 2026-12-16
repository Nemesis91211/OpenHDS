# 研究资料索引

[中文首页](../README.md) · [English](../README.en.md)

资料来自 [FromAtotheZ/OpenHDS](https://github.com/FromAtotheZ/OpenHDS)。多篇基于 HDS2202S V2.5.1，不能直接套用到 HDS272S V11.1.2。每篇保留英文原文。

- [设备参考](DEVICE.md)　汇总 HDS2202S 的板卡、存储和外设信息，定位硬件问题时先确认板型。

- [固件分析笔记](NOTES.md)　记录 V2.5.1 的程序结构和验证过程，查函数地址时注意区分推断与实测。

- [引导程序](device/bootloader.md)　分析启动与升级流程，理解升级文件被拒绝的条件。

- [万用表与信号发生器](device/dmm_and_generator.md)　从仪器端读数和波形输出入手，区分测量芯片、原厂程序与扩展界面的职责。

- [单片机外设与接线](device/mcu_peripherals.md)　对照板上连线查找 MCU 外设、引脚和信号用途。

- [原厂远程命令](device/scpi.md)　查阅原厂命令的处理路径，OpenHDS 扩展命令另见开发文档。

- [存储与校准](device/storage_and_calibration.md)　区分用户配置、文件系统与校准参数。阅读记录时注意不同板型的存储布局。

- [FPGA](fpga_map.md)　寄存器 按功能查找 LS 板的寄存器映射，移植前需要核对硬件版本。

- [示波器上的万用表读数](meter_on_scope_plan.md)　说明如何在波形区下方显示实时值与极值，关注菜单遮挡和刷新时机。

- [传感器换算设计](meter_sensors_design.md)　了解如何把原始电压、电流或电阻转换为工程量，并统一显示、统计和日志单位。

- [传感器第一阶段](meter_sensors_plan.md)　从输入量、换算参数到显示逐步跟踪实现，配合 sensor.c 阅读。

- [线性换算与报警](meter_sensors_plan2.md)　对照斜率、偏移量和报警上下限，检查换算后数值与比较单位是否一致。

- [铂电阻、分贝和电流环](meter_sensors_plan3.md)　重点查看 RTD、dB 参考值和 4–20 mA 的量程边界。

- [波特图设计](bode_design.md)　介绍如何配合信号源扫频，计算不同频率下的增益和相位。

- [全屏绘图](plot_screen_brief.md)　分析 FFT 和波特图可以复用的绘图、按键与屏幕资源。

- [长报文采集](long_capture.md)　以 DMX512 为例，讨论一帧数据超过 8000 个样点时的采集限制。

- [低采样率解码](low_rate_decode.md)　对比每位只有一个或两个样点时，DMX512 和 RDM 解码的可靠性。

- [USB](usb_speed.md)　采样传输 分析读取一帧所需的时间，区分设备采集、命令往返与数据传输开销。

- [内存与程序空间](memory_reclaim.md)　评估可用 RAM 和闪存，增加中文字形前应按目标镜像重新核算。

- [上位机架构](desktop_app.md)　介绍早期桌面端设计和可行性，实际启动参数见桌面端说明。

- [上位机功能调研](desktop_app_features.md)　汇总仪器软件中的候选功能，使用前先确认当前版本是否已实现。

- [屏幕键盘](keypad_plan.md)　追踪数值录入、编辑与确认流程，适合检查单位和输入边界。

- [原厂菜单清单](stock_menus.md)　对照原厂示波器菜单逐项核对列表版的选项、层级和按键。

- [配色主题设计](theme_design.md)　说明预设、自定义主题与桌面编辑器之间的关系。

- [主题固件实现](theme_plan.md)　查找配色应用、保存及回归测试的实施步骤。

- [列表菜单设计](ui_menu_design.md)　从解码菜单了解通用菜单如何组织条目和按键事件。

- [列表菜单实施计划](ui_menu_plan.md)　按实现次序查找菜单引擎、绘制和输入处理任务。

- [菜单开发记录](ui_menu_ledger.md)　按步骤检索上游开发期间的修改和检查结果，当前行为请以代码为准。
