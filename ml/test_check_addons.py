import check_addons
def tao_addon(tmp_path, manifest_text, extra=None):
    addon = tmp_path / "erp_thu"
    addon.mkdir()
    (addon / "__init__.py").write_text("", encoding="utf-8")
    (addon / "__manifest__.py").write_text(manifest_text, encoding="utf-8")
    for name, content in (extra or {}).items():
        target = addon / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return str(addon)
GOOD = "{'name': 'Thu', 'version': '19.0.1.0.0', 'license': 'LGPL-3', 'depends': ['base'], 'data': ['views/v.xml']}"
def test_addon_hop_le_khong_co_loi(tmp_path):
    path = tao_addon(tmp_path, GOOD, {"views/v.xml": "<odoo></odoo>"})
    assert check_addons.check_addon(path) == []
def test_phat_hien_file_data_khong_ton_tai(tmp_path):
    path = tao_addon(tmp_path, GOOD)
    assert any("không tồn tại" in e for e in check_addons.check_addon(path))
def test_phat_hien_version_sai(tmp_path):
    manifest = GOOD.replace("19.0.1.0.0", "18.0.1.0.0")
    path = tao_addon(tmp_path, manifest, {"views/v.xml": "<odoo></odoo>"})
    assert any("19.0" in e for e in check_addons.check_addon(path))
def test_phat_hien_xml_hong_va_python_loi(tmp_path):
    path = tao_addon(tmp_path, GOOD, {"views/v.xml": "<odoo>", "models/m.py": "def f(:\n"})
    errors = check_addons.check_addon(path)
    assert any("XML không hợp lệ" in e for e in errors)
    assert any("lỗi cú pháp" in e for e in errors)
