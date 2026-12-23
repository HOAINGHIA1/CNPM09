import pytest
from mlcommon import splits
def test_group_split_khong_ro_ri_nhom():
    ids = list(range(200))
    groups = [i // 4 for i in ids]
    result = splits.group_split(ids, groups, seed=1)
    group_of = dict(zip(ids, groups))
    assert splits.find_group_leakage(group_of, result) == []
    assert sum(len(v) for v in result.values()) == 200
def test_group_split_ti_le_gan_70_15_15():
    ids = list(range(1000))
    groups = ids
    result = splits.group_split(ids, groups, seed=3)
    assert len(result["train"]) == 700
    assert len(result["val"]) == 150
    assert len(result["test"]) == 150
def test_group_split_lap_lai_cung_seed():
    ids = list(range(50))
    groups = [i % 10 for i in ids]
    assert splits.group_split(ids, groups, seed=7) == splits.group_split(ids, groups, seed=7)
def test_find_group_leakage_phat_hien_ro_ri():
    group_of = {1: "a", 2: "a", 3: "b"}
    assert splits.find_group_leakage(group_of, {"train": [1], "test": [2, 3]}) == ["a"]
def test_chronological_split_giu_thu_tu_thoi_gian():
    result = splits.chronological_split(100)
    assert result["train"] == (0, 70)
    assert result["val"] == (70, 85)
    assert result["test"] == (85, 100)
def test_rolling_origin_104_moc_tuan():
    result = splits.rolling_origin_folds(104, n_folds=3, horizon=12, final_test=12, min_train=52)
    assert result["final_test"] == (92, 104)
    assert [f["test"] for f in result["folds"]] == [(56, 68), (68, 80), (80, 92)]
    for fold in result["folds"]:
        assert fold["train"][1] == fold["test"][0]
        assert fold["test"][1] <= result["final_test"][0]
def test_rolling_origin_thieu_du_lieu_bao_loi():
    with pytest.raises(ValueError):
        splits.rolling_origin_folds(60, n_folds=3, horizon=12, final_test=12, min_train=52)
