# Calculator - GitHub Actions (II)

簡易計算機（+ - * /），每次 push / pull request 到 main 時由 GitHub Actions 自動執行 pytest。

執行：`python calculator.py`
測試：`pytest -v`

功能與測試涵蓋：
- 支援加法（+）、減法（-）、乘法（*）與除法（/）。
- 四種運算皆可處理負數；除數為 0 時會回報錯誤。
- 執行 `pytest -v` 可檢查基本運算、負數、除以 0 與不支援的運算子。
