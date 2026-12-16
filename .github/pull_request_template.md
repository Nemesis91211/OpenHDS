## 修改内容及原因 / What and why

<!-- What the change does, and the issue or discussion it comes from. -->

## 验证方式、机型与构建号 / How it was tested

<!-- Host tests, app tests, emulator; on a scope: which model and build. "Not on a scope" is a fine answer. -->

## 提交前检查 / Checklist

See [CONTRIBUTING.md](https://github.com/Nemesis91211/OpenHDS/blob/main/CONTRIBUTING.md) for the reasons.

- [ ] 已补充回归测试或说明原因 / Tests first: a test that failed before the change and passes with it (or why there is none)
- [ ] 已执行固件主机、上位机及工具测试 / `python fw/test/run_tests.py`, the app's tests and the tool tests pass (the CI runs them)
- [ ] 确认安全模式下不运行新增功能 / Firmware: nothing new runs in safe mode (Back held at power-on)
- [ ] 检查栈预算及升级包，未执行请注明 / Firmware: `tools/stack_check.py` within 520 bytes and `tools/check_package.py` only `ok` (they need OWON's file: say if you could not run them)
- [ ] 未增加危险命令 / No system reset, no flash write, no factory command, nothing on the do-not-send list, no `#`
- [ ] 未包含原厂固件或提取物 / Nothing of OWON's: no update file, flash image, decompile, or text or table from the firmware
- [ ] 已移除私人信息 / Nothing private: no serial number, no recording of a real bus or device ID, no name or e-mail address
- [ ] 已更新相关中英文文档 / Docs updated where it applies: docs/USING.md, README, docs/SCPI.md, docs/CONTINUING.md, desktop/README.md
- [ ] 确认有权按 MIT 许可贡献 / My contribution is mine to give under the MIT licence (no GPL or other incompatible code or text)
