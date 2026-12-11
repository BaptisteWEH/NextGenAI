#!/usr/bin/env python3
"""Reproduce the numeric calculations in TD 3 Pair C analysis.md."""
import argparse
import math
import pandas as pd

def wilson(x, n=20, z=1.96):
    p = x / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n)) / den
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return max(0.0, center-half), min(1.0, center+half)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--call-costs", default="td3/call-costs.csv")
    args = parser.parse_args()
    calls = pd.read_csv(args.call_costs)
    def per_question(model_ids):
        total = calls.loc[calls.model_id.isin(model_ids),
                          "api_equivalent_usd_ex_tax"].sum()
        return total, total/20
    _, c120 = per_question(["openai/gpt-oss-120b"])
    _, c8 = per_question(["openai/gpt-oss-120b",
                          "openai/gpt-oss-20b",
                          "qwen/qwen3.8-27b"])
    tip = 20*(c8 + 0.10 - c120)
    lo0, hi0 = wilson(0)
    lo1, hi1 = wilson(1)
    upper8 = c8 + 0.10 + hi0*200
    upper120 = c120 + hi1*200
    print(f"config2_call_cost_per_question_usd={c120:.9f}")
    print(f"config8_call_cost_per_question_usd={c8:.9f}")
    print(f"tipping_point_usd_per_error={tip:.6f}")
    print(f"wilson_0_of_20={lo0:.6%},{hi0:.6%}")
    print(f"wilson_1_of_20={lo1:.6%},{hi1:.6%}")
    print(f"config8_upper_bound_total_usd_per_question={upper8:.6f}")
    print(f"config2_upper_bound_total_usd_per_question={upper120:.6f}")

if __name__ == "__main__":
    main()
