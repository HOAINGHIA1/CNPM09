import numpy as np
def _arr(x):
    return np.asarray(x, dtype=float)
def mae(y_true, y_pred):
    return float(np.mean(np.abs(_arr(y_true) - _arr(y_pred))))
def wape(y_true, y_pred):
    y_true, y_pred = _arr(y_true), _arr(y_pred)
    total = np.abs(y_true).sum()
    if total == 0:
        raise ValueError("tổng actual bằng 0, hãy dùng mase hoặc mae")
    return float(np.abs(y_true - y_pred).sum() / total)
def mase(y_true, y_pred, y_train, season=1):
    y_train = _arr(y_train)
    scale = np.mean(np.abs(y_train[season:] - y_train[:-season]))
    if scale == 0:
        raise ValueError("chuỗi train không đổi, không tính được mase")
    return float(np.mean(np.abs(_arr(y_true) - _arr(y_pred))) / scale)
def pinball_loss(y_true, y_pred, q):
    diff = _arr(y_true) - _arr(y_pred)
    return float(np.mean(np.maximum(q * diff, (q - 1) * diff)))
def interval_coverage(y_true, lower, upper):
    y_true = _arr(y_true)
    return float(np.mean((y_true >= _arr(lower)) & (y_true <= _arr(upper))))
def seasonal_naive(y_train, horizon, season):
    y_train = _arr(y_train)
    n = len(y_train)
    return np.array([y_train[n - season + (h % season)] for h in range(horizon)])
def macro_f1(y_true, y_pred):
    labels = sorted(set(y_true) | set(y_pred))
    scores = []
    for label in labels:
        tp = sum(1 for t, p in zip(y_true, y_pred) if t == label and p == label)
        fp = sum(1 for t, p in zip(y_true, y_pred) if t != label and p == label)
        fn = sum(1 for t, p in zip(y_true, y_pred) if t == label and p != label)
        if tp == 0:
            scores.append(0.0)
        else:
            precision = tp / (tp + fp)
            recall = tp / (tp + fn)
            scores.append(2 * precision * recall / (precision + recall))
    return float(np.mean(scores))
def ndcg_at_k(relevances_ranked, k):
    rels = _arr(relevances_ranked)
    def dcg(values):
        values = values[:k]
        return float(np.sum((2 ** values - 1) / np.log2(np.arange(2, len(values) + 2))))
    ideal = dcg(np.sort(rels)[::-1])
    if ideal == 0:
        return 0.0
    return dcg(rels) / ideal
def recall_at_k(relevant_flags_ranked, k, n_relevant_total):
    if n_relevant_total == 0:
        return 0.0
    return float(sum(1 for f in relevant_flags_ranked[:k] if f) / n_relevant_total)
def mrr(relevant_flags_ranked):
    for i, f in enumerate(relevant_flags_ranked, start=1):
        if f:
            return 1.0 / i
    return 0.0
def event_precision_recall(true_events, predicted_points):
    hits = 0
    for start, end in true_events:
        if any(start <= p <= end for p in predicted_points):
            hits += 1
    correct = sum(1 for p in predicted_points if any(s <= p <= e for s, e in true_events))
    recall = hits / len(true_events) if true_events else 0.0
    precision = correct / len(predicted_points) if predicted_points else 0.0
    return precision, recall
def bootstrap_ci(scores, n_boot=1000, alpha=0.05, seed=0):
    scores = _arr(scores)
    rng = np.random.default_rng(seed)
    means = [rng.choice(scores, size=len(scores), replace=True).mean() for _ in range(n_boot)]
    return float(np.percentile(means, 100 * alpha / 2)), float(np.percentile(means, 100 * (1 - alpha / 2)))
def paired_bootstrap_diff(scores_a, scores_b, n_boot=1000, alpha=0.05, seed=0):
    diff = _arr(scores_a) - _arr(scores_b)
    return bootstrap_ci(diff, n_boot=n_boot, alpha=alpha, seed=seed)
