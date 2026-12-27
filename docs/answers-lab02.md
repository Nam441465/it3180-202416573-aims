# Lab 02 – Câu hỏi thảo luận

## 1. Vì sao phải đồng bộ `master` trước khi gửi PR?
- Khi làm song song nhiều nhánh, `master` có thể đã có commit mới. Đồng bộ `origin/master` vào nhánh trước giúp tự xử lý xung đột trên máy và chạy thử tích hợp trước khi gửi PR.

## 2. Khi nào không được dùng `rebase`?
- Không rebase nhánh đã chia sẻ công khai mà người khác đang dựa vào (`master`, `release/*`, nhánh chung của nhóm) vì rebase đổi commit SHA, làm lệch lịch sử của đồng đội.

## 3. `feature/*` khác `topic/*` như thế nào?
- `feature/*` dùng cho chức năng nghiệp vụ mới của sản phẩm (`feature/cart-print`, `feature/search-by-title`).
- `topic/*` dùng cho cấu hình, tài liệu hoặc quy trình hỗ trợ (`topic/pr-template`, `topic/use-case-diagram`, `topic/ci-unit-tests`).

## 4. So sánh 3 kiểu merge
- **Merge commit:** giữ nguyên lịch sử từng commit và nhánh gộp; dễ revert cả PR bằng `git revert -m 1`.
- **Squash and merge:** gộp cả nhánh thành 1 commit gọn trên `master`, lịch sử thẳng, nhưng không giữ commit con.
- **Rebase and merge:** giữ từng commit con trên đường thẳng (SHA mới), sạch lịch sử nhưng khó revert cả tính năng bằng 1 lệnh nếu nhiều commit.
