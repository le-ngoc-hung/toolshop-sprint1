# toolshop-sprint1 — Đồ án Automation Testing

[![CI](https://github.com/le-ngoc-hung/toolshop-sprint1/actions/workflows/ci.yml/badge.svg)](https://github.com/le-ngoc-hung/toolshop-sprint1/actions/workflows/ci.yml)

Bộ kiểm thử tự động UI & API bằng **Python + Playwright + pytest** cho hệ thống Toolshop (bao gồm POM, BDD với `pytest-bdd`, chữa test flaky, săn lỗi trên môi trường BUGGY và tích hợp CI/CD GitHub Actions).

## 1. Phân công thành viên

| STT | Họ và tên | Nhiệm vụ chính |
|---|---|---|
| 1 | Lê Ngọc Hùng | Khung Page Object, chữa 5 test flaky (`clinic`), siết 7 assertion (`test_b4_loose.py`), cấu hình job `buggy` trong `ci.yml`, viết & soát test AI |
| 2 | Trung Hiếu | Tái hiện tay và xác minh 5 lỗi thật trên BUGGY, hoàn thiện `docs/BUG_REPORT.md`, Review & Approve Pull Request |
| 3 | Quang Huy | Kiểm thử chéo toàn bộ bộ test trên PROD/BUGGY, tổng hợp bảng test case, cập nhật `README.md` và ảnh bằng chứng CI |

## 2. Cài đặt và cách chạy

### Cài đặt môi trường
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium