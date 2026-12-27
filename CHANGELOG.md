# Changelog

Định dạng theo [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), đánh số theo [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-27
### Fixed
- `search_by_title()` không phân biệt hoa thường (#18, cherry-pick từ `1.0.1`)

## [1.0.1] - 2026-12-27
### Fixed
- `search_by_title()` không phân biệt hoa thường (#18)
### Added
- `Cart.sort_by_title()` và `Cart.sort_by_cost()` (#14)
- `search_by_category()` tìm DVD theo thể loại (#15)
- GitHub Actions CI chạy `unittest` tự động cho mọi PR (#16)

## [1.0.0] - 2026-12-27
### Added
- `Cart.print_cart()` hiển thị danh sách DVD, xử lý giỏ hàng trống (#3)
- `search_by_title()` tìm DVD theo tiêu đề (#4)
- `Cart.total_cost_with_discount(percent)` kèm kiểm tra biên 0–100% (#8, #9)
- Bộ unit tests `tests/test_cart.py` và `tests/test_discount.py`
- Tài liệu `docs/use-case.md` (#5) và `.github/pull_request_template.md` (#2)

### Fixed
- Chặn thêm đĩa DVD thứ 21 vượt quá `MAX_NUMBERS_ORDERED` (#6, #7)
- Sửa công thức tính giảm giá và validate `percent` (#8)
