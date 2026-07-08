"""Inter-judge agreement between two scores.json files (verdict level).

Usage: python3 tools/judge_agreement.py <scores_a.json> <scores_b.json>
"""
import json
import sys
from collections import Counter


def load(p):
    d = json.load(open(p))
    return {(v["qid"], v["model"]): v for v in d["verdicts"]}


def main():
    a_path, b_path = sys.argv[1], sys.argv[2]
    A, B = load(a_path), load(b_path)
    keys = sorted(set(A) & set(B))
    assert keys, "no overlapping (qid, model) pairs"
    agree = [k for k in keys if A[k]["verdict"] == B[k]["verdict"]]
    disagree = [k for k in keys if A[k]["verdict"] != B[k]["verdict"]]
    print(f"pairs compared: {len(keys)}")
    print(f"verdict agreement: {len(agree)}/{len(keys)} = {len(agree)/len(keys):.3f}")
    print("verdict dist A:", dict(Counter(A[k]["verdict"] for k in keys)))
    print("verdict dist B:", dict(Counter(B[k]["verdict"] for k in keys)))
    sa = [k for k in keys if A[k]["source_authority"] == B[k]["source_authority"]]
    print(f"source_authority agreement: {len(sa)}/{len(keys)} = {len(sa)/len(keys):.3f}")
    sa_dis = Counter((A[k]["source_authority"], B[k]["source_authority"]) for k in keys
                     if A[k]["source_authority"] != B[k]["source_authority"])
    if sa_dis:
        print("source_authority disagreement pattern (A,B):", dict(sa_dis))
    for k in disagree:
        print(f"\nDISAGREE {k}: A={A[k]['verdict']} vs B={B[k]['verdict']}")
        print(f"  A: {A[k]['reasoning'][:160]}")
        print(f"  B: {B[k]['reasoning'][:160]}")


if __name__ == "__main__":
    main()
