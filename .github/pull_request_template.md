## Mô tả thay đổi

- Nêu rõ mục đích của PR và các thay đổi chính.

## Loại thay đổi

- [ ] `feat`: Tính năng mới
- [ ] `fix`: Sửa lỗi
- [ ] `refactor`: Tái cấu trúc mã nguồn
- [ ] `docs`: Cập nhật tài liệu
- [ ] `chore`: Bảo trì / cấu hình

## Kiểm tra trước khi merge

- [ ] Đã chạy `npm run type-check` (`uv run mypy src`) không có lỗi
- [ ] Đã chạy `npm run lint` (`uv run ruff check src`) không có lỗi
- [ ] Đã chạy `npm run build` (`uv run python -m compileall src`) thành công
- [ ] Đã cập nhật `.env.example` nếu có thêm biến môi trường mới
