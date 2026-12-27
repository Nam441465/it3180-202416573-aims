# Lab 05 – Câu hỏi thảo luận

## 1. So sánh *upstream first* và *release first* khi xử lý hotfix
- **Release first (học phần):** tạo `hotfix/*` trực tiếp từ `release/lab04`, phát hành nhanh `v1.0.1` rồi `cherry-pick -x` sang `master` và `release/lab05`. Ưu điểm: vá ngay đúng baseline đang chạy mà không kéo tính năng mới chưa kiểm thử. Nhược điểm: nếu quên cherry-pick về `master` thì lỗi có thể quay lại ở release sau.
- **Upstream first (Microsoft):** sửa trên `master` trước rồi cherry-pick xuống các nhánh `release/*`. Ưu điểm: `master` luôn có bản sửa trước (tránh regression). Nhược điểm: cần giữ bản sửa tách rời code mới trên `master` để cherry-pick sạch.

## 2. Nếu quên lan truyền bản sửa sang `release/lab05`, lệnh nào ở Phần F phát hiện?
- `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"` sẽ chỉ hiện 1 bản (trên `master`), thiếu bản trên `release/lab05`.
- `git cherry -v origin/release/lab05 origin/release/lab04` vẫn hiện dấu `+` cho commit sửa lỗi thay vì dấu `-`.
- Vòng lặp chạy kiểm tra trên cả `v1.0.1`, `v1.1.0`, `master` sẽ in `0` ở `v1.1.0` thay vì `1`.

## 3. Vì sao tách commit sửa lỗi khỏi commit nâng phiên bản `1.0.1`?
- Để khi `cherry-pick -x <FIX_SHA>` sang `master` và `release/lab05`, chỉ lan truyền đúng mã sửa lỗi và test, không ghi đè `__version__ = "1.1.0"` bằng `"1.0.1"`.
