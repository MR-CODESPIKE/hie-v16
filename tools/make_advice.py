#!/usr/bin/env python3
"""Make an empty advice file with one entry per disease class.

usage: make_advice.py class_names.json > web/advice.json

Fill "ha" (Hausa, spoken by the app) and "en" for each class with advice checked by
an agronomist or the local extension service. The server shows what you put here.
"""
import json
import sys

raw = json.load(open(sys.argv[1], encoding="utf-8"))


def label_list(o):
    if isinstance(o, dict):
        for key in ("class_names", "classes", "labels"):
            if key in o:
                return label_list(o[key])
        if all(str(k).isdigit() for k in o):
            return [o[k] for k in sorted(o, key=int)]
        return sorted(o, key=o.get)
    return list(o)


print(json.dumps({label: {"ha": "", "en": ""} for label in label_list(raw)}, ensure_ascii=False, indent=2))
