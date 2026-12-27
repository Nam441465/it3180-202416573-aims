# Lab 04 – Câu hỏi thảo luận

## 1. Vì sao chuẩn bị phát hành (nâng version, viết CHANGELOG) trên `master` trước rồi mới tạo `release/lab04`?
- Để nhánh `release/lab04` đóng băng ngay tại baseline hoàn chỉnh (mã nguồn, `__version__`, `CHANGELOG.md` đồng bộ). Nếu sửa trực tiếp trên nhánh release thì `master` sẽ bị lệch phiên bản và thiếu changelog.

## 2. Vì sao `release/*` không bao giờ merge ngược vào `master`? So sánh với GitFlow
- Trên `release/*` có thể phát sinh commit riêng cho dòng phiên bản cũ (ví dụ nâng lên `1.0.1` trong khi `master` đang ở `1.1.0`). Merge ngược sẽ gây xung đột hoặc hạ phiên bản trên `master`. Với Release Flow, bản sửa trên `release/*` được lan truyền bằng `cherry-pick -x`.
- So với GitFlow (duy trì thêm nhánh `develop` dài hạn và thường merge nhánh release vào cả `main` lẫn `develop`), Release Flow đơn giản hơn vì chỉ có một nhánh tích hợp chính là `master`.

## 3. Vì sao lên `1.0.0` mà không phải `0.4.0`?
- Theo SemVer, `0.y.z` dùng cho giai đoạn phát triển ban đầu chưa ổn định (`v0.1.0`–`v0.3.0`). Bản `1.0.0` đánh dấu baseline ổn định đầu tiên có đủ chức năng lõi và bộ unit test kiểm định.
