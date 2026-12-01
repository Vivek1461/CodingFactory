import json
import sys
import xml.etree.ElementTree as ET


def to_key(test_id):
    parts = test_id.split("::")
    module = parts[0][:-3].replace("/", ".")
    return ".".join([module] + parts[1:])


def main(junit_path, f2p_path, p2p_path):
    try:
        root = ET.parse(junit_path).getroot()
    except Exception:
        print(0.0)
        return
    passed = set()
    for case in root.iter("testcase"):
        if any(child.tag in ("failure", "error", "skipped") for child in case):
            continue
        passed.add(f"{case.get('classname')}.{case.get('name')}")
    f2p = [to_key(t) for t in json.load(open(f2p_path))]
    p2p = [to_key(t) for t in json.load(open(p2p_path))]
    if any(t not in passed for t in p2p) or not f2p:
        print(0.0)
        return
    print(round(sum(t in passed for t in f2p) / len(f2p), 4))


if __name__ == "__main__":
    main(*sys.argv[1:4])