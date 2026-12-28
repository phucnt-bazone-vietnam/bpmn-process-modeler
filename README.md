# bpmn-assistant · BA Zone

Skill này giúp BA vẽ sơ đồ quy trình BPMN 2.0 bằng cách mô tả nghiệp vụ bằng lời. Claude hỏi lại những chỗ còn mơ hồ, chốt pool và lane với bạn, cho xem trước sơ đồ, rồi mới xuất file.

> Phát triển bởi **Phúc NT** · [BA Zone](https://bazone.vn), cộng đồng Business Analyst & Product Owner Việt Nam.

## Bạn nhận được gì

| Định dạng | Mở bằng | Dùng khi |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | cần file BPMN chuẩn để chỉnh tiếp |
| `.drawio` | [draw.io](https://app.diagrams.net) | cần sửa hình rồi dán vào tài liệu |
| `.svg` | trình duyệt | cần xem nhanh hoặc chèn ảnh |

Sơ đồ vẽ được theo hướng ngang hoặc dọc, có pool, lane, sequence flow, message flow và boundary event.

## Cài đặt

Skill cần Python 3.8 trở lên và không cần thư viện ngoài.

**Claude Code:**

```bash
git clone https://github.com/phucnt-bazone-vietnam/bpmn-assistant ~/.claude/skills/bpmn-assistant
```

**Claude.ai:** tải file [`dist/bpmn-assistant.skill`](dist/bpmn-assistant.skill), rồi upload ở phần quản lý Skills trong Settings.

## Cách dùng

Bạn chỉ cần mô tả quy trình, ví dụ:

> Vẽ BPMN cho quy trình xử lý đơn hàng. Khách gửi đơn, bộ phận kinh doanh kiểm tra, còn hàng thì kho đóng gói và giao, hết hàng thì từ chối.

Bạn cũng có thể chạy script trực tiếp với file mẫu:

```bash
python scripts/build_bpmn.py examples/duyet-don-hang.json don-hang.bpmn
python scripts/build_bpmn.py examples/duyet-don-hang.json don-hang.drawio --format drawio --orientation vertical
```

Cấu trúc file JSON được mô tả trong [`references/spec-schema.md`](references/spec-schema.md).

## Giới hạn hiện tại

- Script xếp các bước theo đúng thứ tự trong file JSON, mỗi bước một cột. Sơ đồ nhiều nhánh có thể bị rộng và bạn nên chỉnh lại trong Camunda Modeler hoặc draw.io.
- Đường nối được định tuyến đơn giản nên với quy trình phức tạp, một số đường có thể cắt nhau.
- Sub-process chỉ vẽ được ở dạng thu gọn.
- File `.drawio` và `.svg` không vẽ biểu tượng riêng cho từng loại task (user task, service task...).
- Tùy chọn `--flavor camunda` chỉ khai báo file là Camunda 8. Bạn vẫn phải cấu hình job type, form và biểu thức trước khi deploy.

## Cấu trúc thư mục

```
bpmn-assistant/
├── SKILL.md                  # quy trình làm việc của skill
├── scripts/build_bpmn.py     # sinh .bpmn / .drawio / .svg
├── references/               # nguyên tắc mô hình hóa và cấu trúc JSON
├── examples/                 # file JSON mẫu
└── dist/                     # gói .skill để upload
```

## Giấy phép

Dự án dùng giấy phép trong file [LICENSE](LICENSE). Khi phân phối lại, bạn cần ghi công tác giả **Phúc NT / BA Zone**.
