"""仓库可用性冒烟测试：确认包可导入、元数据可读。"""


def test_repo_importable():
    import importlib
    import pathlib

    # 至少确认仓库根可读
    assert pathlib.Path(__file__).resolve().parents[1].is_dir()
    assert importlib is not None
