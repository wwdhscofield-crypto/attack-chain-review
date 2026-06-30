#!/usr/bin/env python3
"""攻击链风险加权计算器

用法:
  python3 tools/risk_calculator.py <合约分> <前端分> <社工分> <资金分>

每个维度 0-100（越高风险越大），输出加权总分和等级。

风险权重：
- 合约: 35%  (资金直接损失)
- 前端: 25%  (用户入口劫持)
- 社工: 20%  (治理/团队长期风险)
- 资金: 20%  (清洗难度/追溯性)

输出格式：
  总分: XX/100
  等级: CRITICAL / HIGH / MEDIUM / LOW
  最大风险维度: ...
"""
import sys

WEIGHTS = {"合约": 0.35, "前端": 0.25, "社工": 0.20, "资金": 0.20}

def calculate(scores):
    total = sum(s * WEIGHTS[k] for k, s in scores.items())
    
    if total >= 75: level = "CRITICAL — 存在明确攻击路径，建议立即修复"
    elif total >= 50: level = "HIGH — 多个维度存在风险，需深度审查"
    elif total >= 25: level = "MEDIUM — 单维度风险，可接受但建议修复"
    else: level = "LOW — 未发现可利用漏洞"

    max_dim = max(scores, key=scores.get)
    
    print(f"总分: {total:.0f}/100")
    print(f"等级: {level}")
    print(f"最大风险维度: {max_dim}")
    print(f"明细: 合约={scores['合约']} 前端={scores['前端']} 社工={scores['社工']} 资金={scores['资金']}")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)
    scores = {
        "合约": int(sys.argv[1]),
        "前端": int(sys.argv[2]),
        "社工": int(sys.argv[3]),
        "资金": int(sys.argv[4]),
    }
    # Validate
    for k, v in scores.items():
        if v < 0 or v > 100:
            print(f"错误：{k}分必须在0-100之间")
            sys.exit(1)
    calculate(scores)
