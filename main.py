"""將同目錄的 line.txt 原樣複製為輸出目錄中的 entry.txt。"""

import os
from pathlib import Path


def main():
    # 以位元組讀寫，避免文字模式轉換換行符號。
    recipe = (Path(__file__).resolve().parent / "line.txt").read_bytes()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(recipe)
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
