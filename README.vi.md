# BPMN Process Modeler · BA Zone

[English](README.md) · **Tiếng Việt**

Skill `bpmn-assistant` giúp BA vẽ sơ đồ quy trình BPMN 2.0 bằng cách mô tả nghiệp vụ bằng lời. Claude hỏi lại những chỗ còn mơ hồ, chốt pool và lane với bạn, cho xem trước sơ đồ, rồi mới xuất file.

> Phát triển bởi **Phúc NT** · [BA Zone](https://bazone.vn), cộng đồng Business Analyst & Product Owner Việt Nam.

![Sơ đồ quy trình xin nghỉ phép và kết quả kiểm tra chuẩn OMG](docs/preview.png)

## Bạn nhận được gì

| Định dạng | Mở bằng | Dùng khi |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | cần file BPMN chuẩn để chỉnh tiếp |
| `.drawio` | [draw.io](https://app.diagrams.net) | cần sửa hình rồi dán vào tài liệu |
| `.svg` | trình duyệt | cần xem nhanh hoặc chèn ảnh |
| `.review.html` | trình duyệt | cần xem sơ đồ và kết quả kiểm tra chuẩn OMG |

Sơ đồ vẽ được theo hướng ngang hoặc dọc, có pool, lane, sequence flow, message flow và boundary event.

## Cài đặt

Skill cần Python 3.8 trở lên. Việc sinh sơ đồ không cần thư viện ngoài. Riêng bước kiểm XSD cần thêm `lxml` (`pip install lxml`).

**Claude Code:**

```bash
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler ~/.claude/skills/bpmn-assistant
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

## Kiểm tra chuẩn OMG

```bash
python scripts/review_bpmn.py don-hang.bpmn don-hang.review.html --download-xsd
```

Mở file HTML bằng trình duyệt để xem sơ đồ và ba kết quả:

1. File có đúng cấu trúc XSD của OMG BPMN 2.0 hay không. Lần đầu chạy, script tải bộ XSD từ gói thư viện BPMN của Camunda trên Maven Central.
2. Sơ đồ có vi phạm luật mô hình thường gặp hay không, ví dụ message flow xuất phát từ start event hoặc task không có luồng đi ra. Bạn bấm vào một lỗi để tô đỏ phần tử đó.
3. Trình đọc bpmn.io có mở được file hay không.

Trang còn có mục "Bố cục", báo những chỗ nhãn đè ký hiệu hoặc đường nối đè nhau. Mục này không thuộc chuẩn OMG.

Trang HTML cần mạng để tải thư viện hiển thị bpmn-js. Kết quả "Đạt" không phải chứng nhận của OMG, vì script chỉ kiểm một phần luật trong đặc tả.

## Giới hạn hiện tại

- Script xếp các bước theo đúng thứ tự trong file JSON, mỗi bước một cột. Sơ đồ nhiều nhánh có thể bị rộng và bạn nên chỉnh lại trong Camunda Modeler hoặc draw.io.
- Script đặt nhãn vào chỗ trống và cho đường nối né ký hiệu, né nhau. Với quy trình phức tạp, một số đường vẫn phải cắt nhau.
- Sub-process chỉ vẽ được ở dạng thu gọn.
- File `.drawio` và `.svg` không vẽ biểu tượng riêng cho từng loại task (user task, service task...).
- Tùy chọn `--flavor camunda` chỉ khai báo file là Camunda 8. Bạn vẫn phải cấu hình job type, form và biểu thức trước khi deploy.

## Cấu trúc thư mục

```
bpmn-process-modeler/
├── SKILL.md                  # quy trình làm việc của skill
├── scripts/build_bpmn.py     # sinh .bpmn / .drawio / .svg
├── scripts/review_bpmn.py    # kiểm tra chuẩn OMG, sinh trang HTML
├── references/               # nguyên tắc mô hình hóa và cấu trúc JSON
├── examples/                 # file JSON mẫu
├── docs/                     # ảnh minh họa
└── dist/                     # gói .skill để upload
```

## Bảo mật

Xem [SECURITY.md](SECURITY.md).

## Giấy phép

Dự án dùng giấy phép trong file [LICENSE](LICENSE). Khi phân phối lại, bạn cần ghi công tác giả **Phúc NT / BA Zone**.
