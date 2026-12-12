#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""with예준 — 그래머 인 유즈 중급(Grammar in Use Intermediate) 142유닛 연속 커리큘럼 빌더.

data/units/*.py 의 UNIT(또는 UNITS 리스트) 정의를 모아 english-curriculum.json 을 만든다.
1단계·2단계 구분 없이 Unit 1 ~ Unit 142 를 하루 한 유닛씩 이어서 공부하는 한 줄 트랙입니다.
(1일차 = Unit 1 … 142일차 = Unit 142)

각 UNIT:
  UNIT = {
    "no": 1, "title": "Unit 1 · 현재진행 (I am doing)",
    "words": [(en, ipa, ko, cat, ex, exKo), ... 6~12개],
    "grammar": [ {key,title,tag,sum,ex:[(en,chunk,ko), ...]}, ... 1~2개 ],
    "questions": [(kind, sub, target('g1'|'g2'|'w03'|...), prompt, [opts], answer, exp), ... 5~10개],
  }
"""
import json, os, sys, glob, importlib.util

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exercises import EXERCISES  # 유닛별 Exercises 문장 연습문제 (발음·어휘 문제 대체)
from exercises_more import MORE_EXERCISES  # Unit 2~142 유닛당 추가 9문항 (15문항 완성)

for _n, _qs in MORE_EXERCISES.items():
    EXERCISES.setdefault(_n, []).extend(_qs)

# 이 유닛들은 유닛 파일의 문제 대신 EXERCISES 의 문제만 씁니다 (책 Exercises 그대로).
REPLACE_ALL_QUESTIONS = {1}

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "english-curriculum.json")
TOTAL = 142

# 책의 큰 갈래 — 유닛 이동 화면에서 묶음 제목으로 씁니다.
PARTS = [
    (1, 6, "현재와 과거"),
    (7, 17, "현재완료와 과거"),
    (18, 24, "미래"),
    (25, 35, "조동사"),
    (36, 39, "If와 wish"),
    (40, 44, "수동태"),
    (45, 46, "간접화법"),
    (47, 50, "의문문과 조동사"),
    (51, 66, "-ing와 부정사"),
    (67, 79, "관사와 명사"),
    (80, 89, "대명사와 한정사"),
    (90, 95, "관계사절"),
    (96, 109, "형용사와 부사"),
    (110, 117, "접속사와 전치사"),
    (118, 133, "전치사"),
    (134, 142, "동사구"),
]


def part_of(n):
    for a, b, name in PARTS:
        if a <= n <= b:
            return name
    return ""


def load_units():
    units = {}
    files = sorted(glob.glob(os.path.join(HERE, "units", "*.py")))
    if not files:
        sys.exit("no unit files")
    for f in files:
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        batch = []
        if hasattr(m, "UNIT"):
            batch.append(m.UNIT)
        if hasattr(m, "UNITS"):
            batch.extend(m.UNITS)
        for u in batch:
            no = int(u["no"])
            if no in units:
                sys.exit("duplicate unit %d in %s" % (no, os.path.basename(f)))
            units[no] = u
    return units


def build(allow_missing=False):
    units = load_units()
    missing = [n for n in range(1, TOTAL + 1) if n not in units]
    if missing and not allow_missing:
        sys.exit("missing units: %s" % missing)

    days, words, grammar, questions = [], [], [], []
    problems = []
    for n in sorted(units):
        u = units[n]
        # 발음·어휘(goi) 문제는 빼고, 그 자리에 Exercises 문장 연습문제를 넣습니다.
        base_qs = [q for q in u["questions"] if q[0] != "goi" and "발음" not in q[1]]
        if n in REPLACE_ALL_QUESTIONS:
            unit_qs = list(EXERCISES.get(n, []))
        else:
            unit_qs = base_qs + list(EXERCISES.get(n, []))
        wid = "u%02dw" % n
        gid = "u%02dg" % n
        qid = "u%02dq" % n
        nw, ng = len(u["words"]), len(u["grammar"])
        if not (6 <= nw <= 12):
            problems.append("unit %d: %d words (6~12)" % (n, nw))
        if not (1 <= ng <= 2):
            problems.append("unit %d: %d grammar (1~2)" % (n, ng))
        # Unit 1은 책 Exercises 1.1~1.4 전체, 나머지 유닛은 15문항까지 씁니다.
        max_q = 30 if n in REPLACE_ALL_QUESTIONS else 20
        if not (5 <= len(unit_qs) <= max_q):
            problems.append("unit %d: %d questions (5~%d)" % (n, len(unit_qs), max_q))
        nex = sum(len(g["ex"]) for g in u["grammar"])
        if not (8 <= nex <= 14):
            problems.append("unit %d: %d examples (8~14)" % (n, nex))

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
            if len(exs) < 3:
                problems.append("unit %d g%d: only %d examples" % (n, i, len(exs)))
            grammar.append({"id": iid, "key": g["key"], "title": g["title"],
                            "tag": g["tag"], "sum": g["sum"], "ex": exs})
            day_g.append(iid)
        # 발음·어휘(goi) 문제는 빼고, 그 자리에 Exercises 문장 연습문제를 넣습니다.
        for i, q in enumerate(unit_qs, 1):
            kind, sub, target, prompt, opts, ans, exp = q
            if not sub.startswith("Exercises"):
                sub = "Exercises %d.%d · %s" % (n, i, sub)
            if target.startswith("g"):
                tg = {"t": "g", "id": "%s%s" % (gid, target[1:])}
            else:
                tg = {"t": "w", "id": "%s%s" % (wid, target[1:])}
            questions.append({"id": "%s%02d" % (qid, i), "kind": kind, "sub": sub,
                              "target": tg, "prompt": prompt, "ipa": "",
                              "options": list(opts), "answer": ans, "exp": exp,
                              "day": n})
        days.append({"day": n, "unit": n, "title": u["title"], "part": part_of(n),
                     "words": day_w, "grammar": day_g})

    out = {
        "version": 5,
        "note": ("with예준 그래머 인 유즈 중급(Grammar in Use Intermediate) 전체 142유닛 — "
                 "1일차 Unit 1부터 142일차 Unit 142까지 하루 한 유닛. 유닛마다 책 주제에 맞는 "
                 "핵심 규칙 2개 · 정독용 예문 8~12개 · 핵심 표현 6~10개 · "
                 "Exercises 문장 연습문제 5~10문항(발음기호·뜻 고르기 문제 없음)."),
        "total": len(days),
        "parts": [{"from": a, "to": b, "name": nm} for a, b, nm in PARTS],
        "stages": {
            "main": {
                "label": "Unit 1~142",
                "name": "그래머 인 유즈 중급 전체 142유닛",
                "days": days, "words": words, "grammar": grammar, "questions": questions,
            }
        },
    }
    if problems:
        for p in problems[:100]:
            print(" -", p)
        sys.exit("unit content problems: %d" % len(problems))

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    return out


def check(out):
    problems = []
    st = out["stages"]["main"]
    en_seen, kk_seen, id_seen = {}, {}, {}
    cats = {}
    for w in st["words"]:
        if w["ko"] in kk_seen:
            print("  (참고) 같은 뜻 %r: %s / %s" % (w["ko"], kk_seen[w["ko"]], w["id"]))
        kk_seen[w["ko"]] = w["id"]
        if w["id"] in id_seen:
            problems.append("dup id %s" % w["id"])
        id_seen[w["id"]] = w["id"]
        en_seen.setdefault(w["en"].strip().lower(), []).append(w["id"])
        if not w["ipa"] or not w["ex"] or not w["exKo"] or not w["ko"] or not w["en"]:
            problems.append("%s empty field" % w["id"])
        if not w["en"].strip().startswith(("a ", "an ", "the ")) and w["en"][:1].isupper():
            problems.append("%s en not lowercase: %r" % (w["id"], w["en"]))
        cats[w["cat"]] = cats.get(w["cat"], 0) + 1
    for en, ids in en_seen.items():
        if len(ids) > 1:
            problems.append("same en %r in %s" % (en, ", ".join(ids)))
    for g in st["grammar"]:
        if g["id"] in id_seen:
            problems.append("dup id %s" % g["id"])
        id_seen[g["id"]] = g["id"]
        if len(g["ex"]) < 3:
            problems.append("%s only %d examples" % (g["id"], len(g["ex"])))
        for e in g["ex"]:
            if not e["en"] or not e["ko"]:
                problems.append("%s empty example" % g["id"])
    gids = {g["id"] for g in st["grammar"]}
    wids = {w["id"] for w in st["words"]}
    for q in st["questions"]:
        if q["id"] in id_seen:
            problems.append("dup id %s" % q["id"])
        id_seen[q["id"]] = q["id"]
        if q["options"][q["answer"]] in ("", None):
            problems.append("%s empty answer" % q["id"])
        if len(q["options"]) != 4:
            problems.append("%s %d options" % (q["id"], len(q["options"])))
        if len(set(q["options"])) != 4:
            problems.append("%s duplicate options" % q["id"])
        if not q["exp"]:
            problems.append("%s no exp" % q["id"])
        if not (0 <= q["answer"] < 4):
            problems.append("%s bad answer index" % q["id"])
        tg = q["target"]
        if tg["t"] == "g" and tg["id"] not in gids:
            problems.append("%s missing grammar target %s" % (q["id"], tg["id"]))
        if tg["t"] == "w" and tg["id"] not in wids:
            problems.append("%s missing word target %s" % (q["id"], tg["id"]))
    # 날짜(일차) 참조 무결성
    for d in st["days"]:
        for wid in d["words"]:
            if wid not in wids:
                problems.append("day %d missing word %s" % (d["day"], wid))
        for gid in d["grammar"]:
            if gid not in gids:
                problems.append("day %d missing grammar %s" % (d["day"], gid))
    return problems


if __name__ == "__main__":
    allow = "--partial" in sys.argv
    out = build(allow_missing=allow)
    probs = check(out)
    st = out["stages"]["main"]
    exs = sum(len(g["ex"]) for g in st["grammar"])
    print("units %d · days %d · words %d · grammar %d (예문 %d) · questions %d"
          % (len(st["days"]), len(st["days"]), len(st["words"]), len(st["grammar"]), exs, len(st["questions"])))
    print("json size %.1f KB" % (os.path.getsize(OUT) / 1024.0))
    if probs:
        print("\nCHECK PROBLEMS (%d):" % len(probs))
        for p in probs[:120]:
            print(" -", p)
        sys.exit(1)
    print("\nOK — wrote", os.path.realpath(OUT))
