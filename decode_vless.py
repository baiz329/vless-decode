import base64
import os
import re
from urllib.parse import parse_qs

INPUT_FILE = "input.txt"
OUTPUT_FILE = "output_standard_vless.txt"

UUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-"
                     r"[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
                     r"[0-9a-fA-F]{12}")

def b64decode_fix(s):
    s = s.strip()
    s += "=" * ((4 - len(s) % 4) % 4)
    return base64.b64decode(s).decode("utf-8", errors="ignore")

def parse(line):
    raw = line.strip()
    if not raw.startswith("vless://"):
        return None

    raw = raw[len("vless://"):]
    base_part, *rest = raw.split("?", 1)
    remarks = ""

    if rest:
        qs = parse_qs(rest[0])
        remarks = qs.get("remarks", [""])[0]

    decoded = b64decode_fix(base_part)

    uuid_match = UUID_RE.search(decoded)
    if not uuid_match:
        print("❌ 无 UUID，跳过：", line)
        return None

    uuid = uuid_match.group(0)

    after_uuid = decoded.split(uuid)[1].lstrip("@")
    if ":" not in after_uuid:
        print("⚠️ 无法提取 host:port =>", decoded)
        return None

    host, port = after_uuid.split(":", 1)

    return (f"vless://{uuid}@{host}:{port}"
            f"?encryption=none&security=none&type=tcp&headerType=none"
            f"#{remarks}")

def main():
    if not os.path.exists(INPUT_FILE):
        print("❌ 输入文件不存在")
        return
    
    lines = open(INPUT_FILE, encoding="utf-8").read().splitlines()
    results = []

    for line in lines:
        res = parse(line)
        if res:
            results.append(res)

    open(OUTPUT_FILE, "w", encoding="utf-8").write("\n".join(results))

    print("✅ 完成 ✅")
    print(f"📄 输出文件: {OUTPUT_FILE}")
    print(f"✅ 成功提取 {len(results)} 条有效节点")

if __name__ == "__main__":
    main()
