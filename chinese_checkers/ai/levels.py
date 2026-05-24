DIFFICULTY_SETTINGS = {
    1: {"name": "简单", "depth": 1, "random_factor": 0.3},
    2: {"name": "中等", "depth": 2, "random_factor": 0.15},
    3: {"name": "困难", "depth": 3, "random_factor": 0.05},
    4: {"name": "专家", "depth": 4, "random_factor": 0.0},
}


def get_difficulty_name(level):
    return DIFFICULTY_SETTINGS.get(level, {}).get("name", "未知")


def get_search_depth(level):
    return DIFFICULTY_SETTINGS.get(level, {}).get("depth", 2)
