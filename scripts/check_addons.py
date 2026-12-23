import ast
import os
import sys
import xml.etree.ElementTree as ET
ROOT = "custom_addons"
REQUIRED_KEYS = ("name", "version", "depends", "license")
def check_addon(path):
    errors = []
    manifest_path = os.path.join(path, "__manifest__.py")
    if not os.path.isfile(manifest_path):
        return [path + ": thiếu __manifest__.py"]
    if not os.path.isfile(os.path.join(path, "__init__.py")):
        errors.append(path + ": thiếu __init__.py")
    try:
        with open(manifest_path, encoding="utf-8") as f:
            manifest = ast.literal_eval(f.read())
    except (ValueError, SyntaxError) as e:
        return errors + [manifest_path + ": không đọc được manifest (" + str(e) + ")"]
    for key in REQUIRED_KEYS:
        if key not in manifest:
            errors.append(manifest_path + ": thiếu khóa " + key)
    if not str(manifest.get("version", "")).startswith("19.0"):
        errors.append(manifest_path + ": version phải bắt đầu bằng 19.0")
    for rel in list(manifest.get("data", [])) + list(manifest.get("demo", [])):
        if not os.path.isfile(os.path.join(path, rel)):
            errors.append(manifest_path + ": khai báo file không tồn tại " + rel)
    for dirpath, _, filenames in os.walk(path):
        for filename in filenames:
            full = os.path.join(dirpath, filename)
            if filename.endswith(".py"):
                try:
                    with open(full, encoding="utf-8") as f:
                        compile(f.read(), full, "exec")
                except SyntaxError as e:
                    errors.append(full + ": lỗi cú pháp dòng " + str(e.lineno))
            elif filename.endswith(".xml"):
                try:
                    ET.parse(full)
                except ET.ParseError as e:
                    errors.append(full + ": XML không hợp lệ (" + str(e) + ")")
    return errors
def main():
    if not os.path.isdir(ROOT):
        print("chưa có thư mục", ROOT)
        return 0
    errors = []
    addons = [d for d in sorted(os.listdir(ROOT)) if os.path.isdir(os.path.join(ROOT, d)) and not d.startswith(".")]
    for name in addons:
        errors += check_addon(os.path.join(ROOT, name))
    for e in errors:
        print("LỖI:", e)
    print("đã kiểm tra", len(addons), "add-on,", len(errors), "lỗi")
    return 1 if errors else 0
if __name__ == "__main__":
    sys.exit(main())
