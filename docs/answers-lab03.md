# Lab 03 – Câu hỏi thảo luận

## 1. Merge base là gì?
- Merge base là commit tổ tiên chung gần nhất của hai nhánh đang merge/rebase. Git so sánh từng nhánh với merge base để xác định thay đổi ở mỗi bên; nếu cả hai cùng sửa một dòng theo hai cách khác nhau thì phát sinh xung đột (conflict).

## 2. Vì sao trên `master` và `release/*` phải dùng `git revert` thay vì `git reset`?
- `git reset` dời con trỏ nhánh và viết lại lịch sử, dễ làm hỏng đồng bộ của người khác và bị branch protection chặn force-push.
- `git revert` tạo commit mới đảo ngược thay đổi cũ, giữ nguyên lịch sử kiểm toán và đi qua Pull Request an toàn (`git revert -m 1 <sha>` với merge commit).

## 3. Vì sao cần commit `test:` tái hiện lỗi trước commit `fix:`?
- Test chạy FAIL trước khi sửa chứng minh test bắt đúng lỗi; sau khi sửa xong test PASS và trở thành regression test ngăn lỗi tái diễn.
