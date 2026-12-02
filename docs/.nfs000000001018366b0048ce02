# 验证记录 · 【S1-BRAND-013】栏目与产品命名规则

## 环境
- Python 3.11 + PyYAML（纯本地校验，无外部依赖、无数据外发）

## 执行
```
$ python3 tools/validate.py
[PASS] 禁用词清单不少于 15 个 —— 实际 20 个
[PASS] 共 6 个栏目 —— 实际 6 个
[PASS] 每个栏目 3 个备选名 —— 全部为 3 个
[PASS] 每个备选名都有自查记录 —— 共 18 个备选名
[PASS] 备选名不含禁用词 —— 无命中
[PASS] 备选名均为 2–6 个汉字 —— 全部合规
OVERALL: PASS
```

## 逐条验收对照
| 验收标准 | 判定方法 | 结果 |
| --- | --- | --- |
| 1. 禁用词清单不少于 15 个 | validate.py 统计 forbidden_words 长度 | 20 个，PASS |
| 2. 6 个栏目各 3 个备选名 | validate.py 统计 columns 与 candidates | 6×3=18，PASS |
| 3. 每个备选名都有自查记录 | validate.py 检查 self_check 四项全真 | 18/18，PASS |

## 排除项
- 不做商标近似检索（属 S1-BRAND-016 工单范围）；命名规则只覆盖本单 6 个栏目与产品线命名。
