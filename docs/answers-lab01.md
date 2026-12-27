# Lab 01 – Câu hỏi thảo luận

## 1. Cấu hình `--global` lưu ở đâu? Khác gì `--local`?
- `--global` lưu ở `~/.gitconfig`, áp dụng cho mọi repository của user trên máy.
- `--local` lưu ở `.git/config` bên trong từng repo, chỉ áp dụng cho repo đó và ghi đè `--global` nếu trùng khóa.

## 2. Vì sao dùng `git mv` thay vì xóa rồi tạo file mới?
- `git mv` vừa đổi đường dẫn file vừa stage luôn thao tác đổi tên, nên `git log --follow -- aims/cart.py` và tab Files changed trên PR nhận diện là `renamed` thay vì mất lịch sử.

## 3. `release/lab01` có phải baseline không?
- Có ở mức bản nộp theo tuần để chốt trạng thái sau Lab 01. Vì nhánh vẫn có thể nhận commit hotfix sau này, ta gắn thêm annotated tag (`v0.1.0`) để định danh bất biến đúng commit phát hành.

## 4. Vì sao không commit thẳng lên `master` dù làm một mình?
- Giữ `master` luôn ở trạng thái chạy ổn định; mọi thay đổi đi qua nhánh riêng và Pull Request để dễ xem diff, chạy kiểm thử/CI và hoàn tác gọn khi cần.
