#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""with예준 — 그래머 인 유즈 중급(Intermediate) 24유닛 커리큘럼 빌더.

data/units/*.py 의 UNIT 정의를 모아 english-curriculum.json 을 만든다.
각 UNIT:
  UNIT = {
    "no": 1, "title": "Unit 1 · 현재진행 (I am doing)",
    "words": [(en, ipa, ko, cat, ex, exKo), ... 12개],
    "grammar": [ {key,title,tag,sum,ex:[(en,chunk,ko), ...]}, {...} ],
    "questions": [(kind, sub, target('g1'|'g2'|'w03'|...), prompt, [opts], answer, exp), ... 10개],
  }
"""
import json, os, sys, glob, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "english-curriculum.json")

STAGES = [
    ("im12", "1단계", "Unit 1~8 · 현재진행·현재·과거·현재완료"),
    ("im3", "2단계", "Unit 9~16 · 현재완료 심화·과거완료·미래·조동사"),
    ("ih", "3단계", "Unit 17~24 · 의무·가정법·수동·관계사·전치사"),
]

def load_units():
    units = {}
    files = sorted(glob.glob(os.path.join(HERE, "units", "u*.py")))
    if not files:
        sys.exit("no unit files")
    for f in files:
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        u = m.UNIT
        units[int(u["no"])] = u
    return units

def build(allow_missing=False):
    units = load_units()
    missing = [n for n in range(1, 25) if n not in units]
    if missing and not allow_missing:
        sys.exit("missing units: %s" % missing)

    stages = {}
    for si, (sid, label, name) in enumerate(STAGES):
        nums = [n for n in range(si * 8 + 1, si * 8 + 9) if n in units]
        days, words, grammar, questions = [], [], [], []
        for n in nums:
            u = units[n]
            wid = "u%02dw" % n
            gid = "u%02dg" % n
            qid = "u%02dq" % n
            if len(u["words"]) != 12:
                sys.exit("unit %d: %d words" % (n, len(u["words"])))
            if len(u["grammar"]) != 2:
                sys.exit("unit %d: %d grammar" % (n, len(u["grammar"])))
            if len(u["questions"]) != 10:
                sys.exit("unit %d: %d questions" % (n, len(u["questions"])))

            day_w, day_g = [], []
            for i, w in enumerate(u["words"], 1):
                en, ipa, ko, cat, ex, exko = w
                iid = "%s%02d" % (wid, i)
                words.append({"id": iid, "en": en, "ipa": ipa, "ko": ko, "cat": cat,
                              "ex": ex, "exKo": exko})
                day_w.append(iid)
            for i, g in enumerate(u["grammar"], 1):
                iid = "%s%d" % (gid, i)
                exs = []
                for e in g["ex"]:
                    en, chunk, ko = e
                    exs.append({"en": en, "chunk": chunk, "ko": ko})
                grammar.append({"id": iid, "key": g["key"], "title": g["title"],
                                "tag": g["tag"], "sum": g["sum"], "ex": exs})
                day_g.append(iid)
            for i, q in enumerate(u["questions"], 1):
                kind, sub, target, prompt, opts, ans, exp = q
                if target.startswith("g"):
                    tg = {"t": "g", "id": "%s%s" % (gid, target[1:])}
                else:
                    tg = {"t": "w", "id": "%s%s" % (wid, target[1:])}
                if len(opts) != 4:
                    sys.exit("unit %d q%d: %d options" % (n, i, len(opts)))
                if not (0 <= ans < 4):
                    sys.exit("unit %d q%d: bad answer" % (n, i))
                questions.append({"id": "%s%02d" % (qid, i), "kind": kind, "sub": sub,
                                  "target": tg, "prompt": prompt, "ipa": "",
                                  "options": list(opts), "answer": ans, "exp": exp,
                                  "day": n - si * 8})
            days.append({"day": n - si * 8, "title": u["title"],
                         "words": day_w, "grammar": day_g})
        stages[sid] = {"label": label, "name": name, "days": days,
                       "words": words, "grammar": grammar, "questions": questions}

    out = {
        "version": 3,
        "note": ("with예준 그래머 인 유즈 중급(Grammar in Use Intermediate) 커리큘럼 — "
                 "1단계 Unit 1~8 · 2단계 Unit 9~16 · 3단계 Unit 17~24, 유닛마다 책 본문·예문을 따라 읽는 "
                 "예문 10~14개 · 핵심 표현 12개 · 연습문제 10문항."),
        "stages": stages,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return out

def check(out):
    problems = []
    for sid, st in out["stages"].items():
        kos, ens, ipas = {}, {}, {}
        for w in st["words"]:
            for val, seen, label in ((w["ko"], kos, "ko"), (w["en"], ens, "en"), (w["ipa"], ipas, "ipa")):
                if val in seen and seen[val] != w["id"]:
                    problems.append("%s dup %s %r: %s / %s" % (sid, label, val, seen[val], w["id"]))
                seen[val] = w["id"]
            if not w["ipa"] or not w["ex"] or not w["exKo"]:
                problems.append("%s %s empty field" % (sid, w["id"]))
        for g in st["grammar"]:
            if len(g["ex"]) < 5:
                problems.append("%s %s only %d examples" % (sid, g["id"], len(g["ex"])))
        for q in st["questions"]:
            if q["options"][q["answer"]] in ("", None):
                problems.append("%s %s empty answer" % (sid, q["id"]))
            if len(set(q["options"])) != 4:
                problems.append("%s %s duplicate options" % (sid, q["id"]))
            if not q["exp"]:
                problems.append("%s %s no exp" % (sid, q["id"]))
    return problems

if __name__ == "__main__":
    out = build()
    probs = check(out)
    for sid, st in out["stages"].items():
        exs = sum(len(g["ex"]) for g in st["grammar"])
        print("%s: days %d, words %d, grammar %d (예문 %d), questions %d"
              % (sid, len(st["days"]), len(st["words"]), len(st["grammar"]), exs, len(st["questions"])))
    if probs:
        print("\nCHECK PROBLEMS (%d):" % len(probs))
        for p in probs[:80]:
            print(" -", p)
        sys.exit(1)
    print("\nOK — wrote", os.path.realpath(OUT))
