import hashlib
import json
from mlcommon import manifest
def test_manifest_co_checksum_va_so_dong(tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "kpi.csv").write_text("tuan,doanh_thu\n1,100\n2,120\n3,90\n", encoding="utf-8")
    result = manifest.build_manifest(str(data), "kpi-mau", "tự tạo cho test", "CC0", "2026-12-22")
    assert result["name"] == "kpi-mau"
    info = result["files"][0]
    assert info["path"] == "kpi.csv"
    assert info["rows"] == 3
    assert info["columns"] == ["tuan", "doanh_thu"]
    expected = hashlib.sha256((data / "kpi.csv").read_bytes()).hexdigest()
    assert info["sha256"] == expected
def test_cli_ghi_file_json(tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "a.csv").write_text("x\n1\n", encoding="utf-8")
    out = tmp_path / "out" / "m.json"
    manifest.main([str(data), "--name", "n", "--source", "s", "--license", "l", "--collected-on", "2026-12-22", "--out", str(out)])
    saved = json.loads(out.read_text(encoding="utf-8"))
    assert saved["files"][0]["rows"] == 1
