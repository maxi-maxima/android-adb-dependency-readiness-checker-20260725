# android-adb-dependency-readiness-checker-20260725

Finds scripts and docs that depend on fragile on-device ADB workflows and prints a migration readiness report.

## 解决的痛点
Android platform changes can break developer automation that assumes adb is available everywhere.

## 为什么现在值得做
Hacker News highlighted Android on-device ADB restrictions today; teams need a fast audit before CI and device workflows break.

## 安装 / 运行
仅需要 Python 3.11+。

```bash
python android_adb_dependency_readiness_checker.py --help
python android_adb_dependency_readiness_checker.py examples/android-workflow.txt
```

## 示例
输入文件：`examples/android-workflow.txt`

```bash
python android_adb_dependency_readiness_checker.py examples/android-workflow.txt
```

## 自检
```bash
python -m unittest discover -s tests
```

## 路线图
- Add Gradle task discovery
- Export GitHub issue templates
- Support allowlist policies

## 许可证
MIT
