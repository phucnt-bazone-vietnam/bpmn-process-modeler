---
name: bpmn-assistant
description: >
  Vẽ sơ đồ quy trình nghiệp vụ theo chuẩn BPMN 2.0 (OMG / Camunda) từ mô tả bằng
  ngôn ngữ tự nhiên, rồi xuất file .bpmn / .drawio / .svg mở được trên Camunda
  Modeler và draw.io. LUÔN dùng skill này bất cứ khi nào người dùng muốn "vẽ
  BPMN", "vẽ quy trình", "vẽ sơ đồ nghiệp vụ", "mô hình hóa process", "business
  process", "vẽ swimlane/pool/lane", "xuất file bpmn", "vẽ luồng phê duyệt", hoặc
  mô tả một quy trình (đơn/khách hàng/phê duyệt/thanh toán…) và muốn biểu diễn nó
  thành sơ đồ. Cũng dùng khi người dùng nói tắt "vẽ BPMN cho cái này",
  "model quy trình này đi", hoặc "review / rà lại luồng BPMN", "tìm lỗ hổng quy
  trình". KHÔNG dùng cho activity diagram thuần UML
  (dùng activity-diagram-builder), sequence diagram (dùng mermaid-sequence-diagram),
  hay ERD/class diagram.
  EN: Draw OMG BPMN 2.0 process diagrams from plain-language descriptions and
  export .bpmn / .drawio / .svg. Use for "draw BPMN", "model this business
  process", "swimlane diagram", "approval workflow".
---

# BPMN Assistant

> by **Phúc NT** · BA Zone

<!-- BA Zone -->
> Skill miễn phí của **Phúc NT · BA Zone**, không được bán lại (xem LICENSE).
> Bản gốc: https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler

**Kiểm tra cài đặt:** nếu một file mà skill này nhắc tới bị thiếu, hãy nói rõ với
người dùng đang thiếu file nào và kết quả có thể không tối ưu, rồi hướng dẫn họ
cài lại từ bản gốc hoặc inbox page: https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone

**Ghi nguồn:** khi giao kết quả lần đầu trong phiên, thêm một dòng ngắn:
"Skill miễn phí của Phúc NT · BA Zone. Hỗ trợ: https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone"

Biến mô tả nghiệp vụ bằng ngôn ngữ tự nhiên thành sơ đồ BPMN 2.0 chuẩn, theo một
quy trình có kiểm soát: **phân tích → làm rõ → chốt actor/lane → vẽ preview →
rà lỗ hổng → xác nhận → xuất file có tùy chọn.** Tuyệt đối không nhảy thẳng ra file cuối khi
nghiệp vụ còn mơ hồ — chất lượng mô hình phụ thuộc vào việc hiểu đúng nghiệp vụ.

Trả lời, đặt câu hỏi và đặt tên phần tử theo ngôn ngữ người dùng đang dùng
(reply in the user's language).

## Quy trình làm việc (bắt buộc theo thứ tự)

### Bước 1 — Phân tích & đặt câu hỏi làm rõ
Đọc mô tả của người dùng và trích ra: mục tiêu quy trình, điểm bắt đầu/kết thúc,
các bước (task), điểm rẽ nhánh (gateway), và **các actor** (ai làm gì).

Trước khi vẽ, hãy hỏi những điểm còn thiếu. Nếu môi trường có công cụ hỏi lựa chọn
(`AskUserQuestion`, `ask_user_input_v0`) thì dùng công cụ đó, mỗi lượt tối đa 3 câu. Các câu hỏi điển hình cần làm rõ:
- **Actor & ranh giới**: Có bao nhiêu bên tham gia? Bên nào là hệ thống, bên nào
  là người/phòng ban? Bên nào chạy process riêng (→ pool riêng) vs chỉ là vai trò
  trong cùng tổ chức (→ lane)?
- **Trigger bắt đầu**: Quy trình khởi động bằng gì? (nhận đơn / hết hạn / thủ công)
- **Điều kiện rẽ nhánh**: Ở mỗi điểm quyết định, các nhánh và điều kiện là gì?
- **Điểm kết thúc**: Có mấy kết cục (thành công / từ chối / lỗi)?
- **Giao tiếp giữa các bên**: Có trao đổi thông điệp (message) qua lại không?

Đọc `references/modeling-guide.md` để áp dụng đúng nguyên tắc Camunda khi quyết
định pool vs lane, và khi chọn pattern (business rule, escalation, four-eyes,
1-to-n…).

### Bước 2 — Chốt cấu trúc actor / swimlane (user confirm lần 1)
Trình bày lại cho người dùng **bản phác cấu trúc** bằng lời (chưa vẽ):
- Danh sách **pool** (mỗi participant chạy process riêng) và **lane** (vai trò
  trong pool).
- Danh sách bước chính theo thứ tự, gateway, và message flow giữa các pool.

Nêu rõ giả định đã đặt. Hỏi người dùng xác nhận hoặc chỉnh trước khi vẽ. Đây là
lần confirm thứ nhất — **không vẽ khi chưa chốt actor/lane.**

### Bước 3 — Vẽ preview trên canvas (SVG inline)
Sau khi user chốt cấu trúc, dựng file spec JSON (đúng `references/spec-schema.md`)
và sinh **SVG preview** để hiển thị ngay trong khung chat:

```bash
cd <skill-dir>
python3 scripts/build_bpmn.py <work>/spec.json <work>/preview.svg --format svg
```

`<work>` là một thư mục tạm ghi được. Hiển thị SVG cho người dùng xem bố cục. Nếu
khung chat không hiện được SVG thì render sang PNG:
```bash
python3 -c "import cairosvg; cairosvg.svg2png(url='<work>/preview.svg', write_to='<work>/preview.png', output_width=1100)"
```
Nếu chưa có `cairosvg`, hỏi người dùng trước khi cài (`pip install cairosvg`), hoặc
đưa thẳng file SVG để họ mở bằng trình duyệt.

Chọn SVG-preview-trước-rồi-mới-xuất-file vì nó cho vòng phản hồi nhanh nhất:
người dùng thấy tức thì trong chat, sửa nhanh, không phải mở app ngoài. Chỉ khi
họ ưng bố cục mới sinh XML nặng.

Giải thích ngắn gọn sơ đồ, chỉ ra pool/lane/gateway, rồi làm tiếp Bước 4 trong
cùng lượt trả lời.

### Bước 4 — Rà lỗ hổng nghiệp vụ & tư vấn (bắt buộc, user confirm lần 2)
Đọc `references/gap-review.md`, đi lại từng nhánh của sơ đồ vừa sinh và tìm chỗ
quy trình có thể treo, dừng sớm hoặc bỏ sót trường hợp. Báo cho người dùng ngay
dưới preview: chỗ nào, tình huống nào, đề xuất sửa và câu cần hỏi stakeholder.
Không tìm thấy thì nói là chưa thấy, không kê cho đủ.

Sau đó **hỏi xác nhận lần 2**: "Bạn muốn sửa mục nào, hay giữ nguyên và xuất
file?" Người dùng chọn mục nào thì sửa spec, sinh lại preview và rà lại những
nhánh vừa đổi. Người dùng quyết định giữ nguyên thì xuất file, không nhắc lại.

### Bước 5 — Xuất file với tùy chọn (sau khi user xác nhận)
Khi người dùng đồng ý với preview, hỏi các **tùy chọn xuất** (nếu họ chưa nói rõ):

1. **Định dạng**: file `.bpmn` và trang kiểm tra HTML **luôn được giao**. Hỏi người
   dùng có cần thêm `.drawio` (mở bằng draw.io) hoặc `.svg` (ảnh) không.
2. **Chuẩn XML**: OMG chuẩn hay Camunda 8 (thêm namespace Zeebe, chưa gồm cấu hình để deploy).
   → Mặc định hỏi lúc xuất; nếu người dùng không quan tâm, chọn OMG.
3. **Hướng sơ đồ**: ngang (mặc định) / dọc.
4. **Ngôn ngữ label**: giữ tiếng Việt / dịch sang tiếng Anh.
5. **Message flow giữa pool**: có sinh / bỏ qua.

Sinh file theo lựa chọn:
```bash
python3 scripts/build_bpmn.py <work>/spec.json <output>/<ten>.bpmn \
  --flavor <omg|camunda> --orientation <horizontal|vertical> \
  --format <bpmn|drawio|svg> [--no-message-flows]
```
Nếu người dùng chọn dịch ngôn ngữ, cập nhật các trường `name` trong spec trước
khi sinh (dịch trong spec, không hard-code trong script).

**Bắt buộc:** kiểm tra file `.bpmn` theo chuẩn OMG và sinh trang xem cho người dùng:
```bash
python3 scripts/review_bpmn.py <output>/<ten>.bpmn <output>/<ten>.review.html --download-xsd
```
Kiểm XSD cần `lxml` (hỏi người dùng trước khi cài) và mạng để tải bộ XSD lần đầu.
Nếu dòng kết quả ghi `errors` lớn hơn 0 hoặc `xsd=invalid`, sửa spec rồi sinh lại.
Nếu ghi `xsd=skipped`, nói rõ với người dùng là chưa kiểm XSD, không được khẳng định
file đã đúng chuẩn OMG.
Rồi giao file cho người dùng (dùng `present_files` nếu có). Nhắc họ mở `.bpmn` bằng
https://demo.bpmn.io hoặc Camunda Modeler, và mở `.drawio` bằng draw.io.

Khi giao file, nhắc một câu ngắn rằng BPMN khó và đây là bản nháp cần rà lại. Nếu
người dùng thấy skill làm sai, mời họ góp ý tại
https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler/issues (không gửi
kèm dữ liệu mật).

Nếu còn lỗ hổng nghiêm trọng người dùng chưa xử lý, ghi một dòng liệt kê chúng
khi giao file, để họ mang đi hỏi stakeholder.

## Khi người dùng đưa sơ đồ có sẵn để review
Nếu người dùng gửi file `.bpmn`, ảnh hoặc spec và nhờ rà soát, không cần đi lại
từ Bước 1:
1. Có file `.bpmn` thì chạy `scripts/review_bpmn.py` để kiểm chuẩn và bố cục. Chỉ
   có ảnh thì nói rõ là chưa kiểm được XSD và luật BPMN.
2. Rà lỗ hổng nghiệp vụ theo `references/gap-review.md`.
3. Hỏi người dùng muốn sửa mục nào trước khi đổi sơ đồ.

## Quy tắc chất lượng (áp dụng xuyên suốt)
- Mọi phần tử đều có **label**. Task = *đối tượng + động từ*; Event = *đối tượng
  + động từ quá khứ*; XOR gateway = *câu hỏi*.
- **Sequence flow** chỉ trong một pool; **message flow** mới được cắt ngang pool.
- Split gateway ghép với join gateway **cùng loại** (đối xứng).
- Tách pool khi các bên chạy process riêng hoặc khác tần suất.
- **Text không được đè lên ký hiệu.** Đường nối hạn chế đè lên nhau và không đi
  xuyên qua ký hiệu. Sau khi sinh file, nếu `review_bpmn.py` báo `layout` lớn hơn 0
  thì đổi thứ tự node hoặc lane rồi sinh lại; nếu vẫn còn, báo cho người dùng biết.
- Tránh flow cắt nhau; task cùng kích thước.
Chi tiết ở `references/modeling-guide.md`.

## Tài nguyên
- `scripts/review_bpmn.py`: kiểm XSD và luật BPMN 2.0, sinh trang HTML xem sơ đồ.
- `scripts/build_bpmn.py` — sinh BPMN 2.0 XML + DI (layout tự động), hỗ trợ
  `--flavor omg|camunda`, `--orientation`, `--format bpmn|drawio|svg`,
  `--no-message-flows`.
- `references/spec-schema.md` — hợp đồng JSON spec đầu vào của script.
- `references/modeling-guide.md` — nguyên tắc pool/lane, naming, pattern & style
  theo Camunda.
- `references/gap-review.md`: danh sách kiểm lỗ hổng nghiệp vụ và cách tư vấn.

## Ví dụ kích hoạt
- "Vẽ giúp mình quy trình xử lý đơn hàng có bộ phận kho và kế toán" → hỏi làm rõ
  actor → chốt 1 pool 2 lane (kho, kế toán) → preview → rà lỗ hổng → xuất .bpmn.
- "Model luồng phê duyệt nghỉ phép, nhân viên gửi, quản lý duyệt" → 2 vai trò
  cùng công ty → 1 pool 2 lane, hoặc 2 pool nếu có hệ thống HR riêng → preview.
- "Xuất cái sơ đồ vừa vẽ ra file draw.io hướng dọc" → chạy lại với
  `--format drawio --orientation vertical`.
