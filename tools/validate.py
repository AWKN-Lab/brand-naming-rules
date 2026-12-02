#!/usr/bin/env python3
"""【S1-BRAND-013】命名规则自检脚本：逐条核对验收标准并打印判定。"""
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML 未安装：pip install pyyaml")
    sys.exit(2)

data = yaml.safe_load(Path(__file__).resolve().parents[1].joinpath("data/naming-rules.yaml").read_text(encoding="utf-8"))

checks = []
forbidden = data["forbidden_words"]
checks.append(("禁用词清单不少于 15 个", len(forbidden) >= 15, f"实际 {len(forbidden)} 个"))

columns = data["columns"]
checks.append(("共 6 个栏目", len(columns) == 6, f"实际 {len(columns)} 个"))
checks.append(("每个栏目 3 个备选名", all(len(c["candidates"]) == 3 for c in columns),
               "全部为 3 个" if all(len(c["candidates"]) == 3 for c in columns) else "存在缺失"))

names = [cand["name"] for c in columns for cand in c["candidates"]]
self_check_ok = all(all(cand["self_check"].values()) for c in columns for cand in c["candidates"])
checks.append(("每个备选名都有自查记录", self_check_ok, f"共 {len(names)} 个备选名"))

hit = [n for n in names if any(w in n for w in forbidden)]
checks.append(("备选名不含禁用词", not hit, "无命中" if not hit else f"命中：{hit}"))

bad_len = [n for n in names if not (2 <= len(n) <= 6)]
checks.append(("备选名均为 2–6 个汉字", not bad_len, "全部合规" if not bad_len else f"越界：{bad_len}"))

all_pass = True
for label, ok, detail in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label} —— {detail}")
    all_pass = all_pass and ok
print("OVERALL:", "PASS" if all_pass else "FAIL")
sys.exit(0 if all_pass else 1)
