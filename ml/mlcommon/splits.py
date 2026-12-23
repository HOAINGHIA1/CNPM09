import random
def group_split(ids, groups, ratios=(0.7, 0.15, 0.15), seed=42):
    unique_groups = sorted(set(groups))
    random.Random(seed).shuffle(unique_groups)
    n_train = int(len(unique_groups) * ratios[0])
    n_val = int(len(unique_groups) * ratios[1])
    group_to_split = {}
    for i, g in enumerate(unique_groups):
        if i < n_train:
            group_to_split[g] = "train"
        elif i < n_train + n_val:
            group_to_split[g] = "val"
        else:
            group_to_split[g] = "test"
    result = {"train": [], "val": [], "test": []}
    for item, g in zip(ids, groups):
        result[group_to_split[g]].append(item)
    return result
def chronological_split(n_points, val_ratio=0.15, test_ratio=0.15):
    n_test = int(n_points * test_ratio)
    n_val = int(n_points * val_ratio)
    n_train = n_points - n_val - n_test
    return {
        "train": (0, n_train),
        "val": (n_train, n_train + n_val),
        "test": (n_train + n_val, n_points),
    }
def rolling_origin_folds(n_points, n_folds=3, horizon=12, final_test=12, min_train=52):
    usable = n_points - final_test
    folds = []
    for k in range(n_folds):
        test_end = usable - (n_folds - 1 - k) * horizon
        test_start = test_end - horizon
        if test_start < min_train:
            raise ValueError("không đủ dữ liệu cho số fold yêu cầu")
        folds.append({"train": (0, test_start), "test": (test_start, test_end)})
    return {"folds": folds, "final_test": (usable, n_points)}
def find_group_leakage(group_of, splits):
    seen = {}
    leaked = set()
    for split_name, items in splits.items():
        for item in items:
            g = group_of[item]
            if g in seen and seen[g] != split_name:
                leaked.add(g)
            seen.setdefault(g, split_name)
    return sorted(leaked)
