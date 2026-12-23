import numpy as np
import pytest
from mlcommon import metrics
def test_wape_tinh_dung():
    assert metrics.wape([100, 100], [90, 110]) == pytest.approx(0.1)
def test_wape_tong_bang_0_bao_loi():
    with pytest.raises(ValueError):
        metrics.wape([0, 0], [1, 1])
def test_mase_bang_1_khi_bang_naive():
    y_train = [1, 2, 3, 4, 5]
    assert metrics.mase([6], [5], y_train, season=1) == pytest.approx(1.0)
def test_seasonal_naive_lap_lai_mua_cuoi():
    forecast = metrics.seasonal_naive([1, 2, 3, 4, 5, 6], horizon=5, season=3)
    assert forecast.tolist() == [4, 5, 6, 4, 5]
def test_pinball_q_0_5_bang_nua_mae():
    y, p = [10, 20], [12, 17]
    assert metrics.pinball_loss(y, p, 0.5) == pytest.approx(0.5 * metrics.mae(y, p))
def test_coverage_khoang_tin_cay():
    assert metrics.interval_coverage([1, 5, 10], [0, 0, 0], [2, 4, 12]) == pytest.approx(2 / 3)
def test_macro_f1_hoan_hao_va_sai_het():
    assert metrics.macro_f1(["a", "b", "a"], ["a", "b", "a"]) == pytest.approx(1.0)
    assert metrics.macro_f1(["a", "b"], ["b", "a"]) == pytest.approx(0.0)
def test_ndcg_xep_dung_la_1_xep_nguoc_nho_hon_1():
    assert metrics.ndcg_at_k([2, 1, 0], 3) == pytest.approx(1.0)
    assert metrics.ndcg_at_k([0, 1, 2], 3) < 1.0
def test_recall_at_k_va_mrr():
    flags = [False, True, False, True]
    assert metrics.recall_at_k(flags, 2, 2) == pytest.approx(0.5)
    assert metrics.mrr(flags) == pytest.approx(0.5)
    assert metrics.mrr([False, False]) == 0.0
def test_event_precision_recall():
    precision, recall = metrics.event_precision_recall([(10, 12), (30, 31)], [11, 50])
    assert precision == pytest.approx(0.5)
    assert recall == pytest.approx(0.5)
def test_bootstrap_ci_chua_trung_binh_va_lap_lai_duoc():
    scores = np.linspace(0.4, 0.6, 50)
    low, high = metrics.bootstrap_ci(scores, n_boot=500, seed=1)
    assert low <= scores.mean() <= high
    assert (low, high) == metrics.bootstrap_ci(scores, n_boot=500, seed=1)
def test_paired_bootstrap_cho_thay_model_tot_hon():
    base = np.full(40, 0.5)
    model = base - 0.1
    low, high = metrics.paired_bootstrap_diff(base, model, n_boot=300, seed=2)
    assert low > 0
