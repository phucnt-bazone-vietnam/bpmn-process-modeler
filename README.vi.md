# BPMN Process Modeler · BA Zone

> **Skill miễn phí của Phúc NT · BA Zone.** Không được bán lại (xem [LICENSE](LICENSE)). Nếu bạn phải trả tiền để có skill này, hãy [báo cho BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
> Bạn cần cài **đủ toàn bộ thư mục**, thiếu file thì skill chạy không tối ưu. Cần hỗ trợ, hãy [inbox page BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
>
> *Free skill by Phúc NT · BA Zone. Resale is not allowed. Install the whole folder; for help, message the page.*

[English](README.md) · **Tiếng Việt**

Skill `bpmn-assistant` giúp BA vẽ sơ đồ quy trình BPMN 2.0 bằng cách mô tả nghiệp vụ bằng lời. Claude hỏi lại những chỗ còn mơ hồ, chốt pool và lane với bạn, cho xem trước sơ đồ, chỉ ra những lỗ hổng nghiệp vụ còn lại, rồi mới xuất file.

> Phát triển bởi **Phúc NT** · [BA Zone](https://bazone.vn), cộng đồng Business Analyst & Product Owner Việt Nam.

![Sơ đồ BPMN quy trình tuyển dụng, đoạn từ đề xuất Offer đến tiếp nhận nhân sự](docs/sample-recruitment.png)

*Ví dụ: giai đoạn Offer và Onboarding của một quy trình tuyển dụng, được vẽ lại thành sơ đồ riêng. Bố cục đã được chỉnh thêm sau khi vẽ nháp, nên bản đầu tiên skill xuất ra sẽ đơn giản hơn. [Xem toàn bộ sơ đồ](docs/sample-recruitment-full.png).*

## Skill này làm được gì?

**Bạn viết nghiệp vụ bằng lời, skill giúp bạn vẽ thành sơ đồ BPMN.**

Bạn cứ viết bình thường như đang nhắn cho đồng nghiệp: ai làm việc gì, chỗ nào phải quyết định, khi nào thì xong. Không cần nhớ hết ký hiệu BPMN mới bắt đầu được.

Đọc xong, skill sẽ hỏi lại những chỗ chưa rõ, chẳng hạn đơn bị từ chối thì làm gì tiếp, hay bước này do bộ phận nào phụ trách. Sau đó hai bên thống nhất các vai trò tham gia, bạn xem trước sơ đồ, thấy ổn thì mới xuất file.

File xuất ra vẫn sửa được. Bạn mở `.bpmn` bằng Camunda Modeler, mở `.drawio` bằng draw.io, hoặc lấy ảnh `.svg` chèn vào tài liệu. Riêng file `.bpmn` còn được kiểm tra theo cấu trúc chuẩn OMG và các luật mô hình hóa thường gặp.

Có một điều mình thấy hữu ích là mấy câu skill hỏi lại thường trúng vào chỗ nghiệp vụ còn thiếu. Bạn có thể mang luôn những câu đó đi hỏi stakeholder.

**Bạn thử với câu này xem:**

> Vẽ quy trình xin nghỉ phép: nhân viên gửi đơn, quản lý duyệt. Nếu được duyệt thì nhân sự cập nhật số ngày phép, nếu không thì báo lại cho nhân viên.

Sơ đồ đầu tiên chỉ là bản nháp. Bạn vẫn nên ngồi rà lại với người đang làm quy trình đó.

## Skill review sơ đồ cho bạn

Một sơ đồ đúng chuẩn BPMN vẫn có thể sai nghiệp vụ. Vì vậy, sau khi vẽ preview, skill đi lại từng nhánh và tìm những chỗ quy trình có thể treo, dừng sớm hoặc bỏ sót trường hợp. Bạn cũng có thể gửi một sơ đồ có sẵn và nhờ "review lại luồng BPMN".

Skill soát theo [danh sách 10 câu hỏi](references/gap-review.md), ví dụ:

- Ứng viên, khách hàng hoặc đối tác không trả lời thì quy trình đi đâu?
- Một đơn hoặc một hồ sơ bị loại thì những cái còn lại có được xử lý tiếp không?
- Vòng lặp nào chưa có điểm dừng?
- Ai đó hủy giữa chừng thì việc đã làm được thu hồi ra sao?

Mỗi lỗ hổng được nêu kèm vị trí trên sơ đồ, tình huống gây lỗi, đề xuất sửa và câu cần hỏi stakeholder. Bạn chọn mục nào cần sửa. Skill không tự đặt ra chính sách như số ngày chờ hay số lần thương lượng.

**Ví dụ:** với sơ đồ Offer và Onboarding ở đầu trang, skill chỉ ra ba lỗ hổng nghiêm trọng. Sơ đồ dưới đây là bản đã sửa:

| Lỗ hổng | Cách sửa |
|---|---|
| Ứng viên im lặng thì quy trình đứng mãi | Thêm nhánh quá hạn 5 ngày ở ba điểm chờ |
| Director không duyệt mức lương mới thì ứng viên bị loại | Gửi lại Offer cũ nếu đã từng gửi |
| Ứng viên rút lui nhưng không có đường xử lý | Thêm nhánh rút lui, thu hồi tài khoản và thiết bị, báo Hiring Manager |

![Sơ đồ BPMN Offer và Onboarding sau khi sửa theo kết quả review](docs/sample-offer-onboarding-reviewed.png)

*Mốc 5 ngày và việc giữ Offer cũ là quyết định của người dùng trong ví dụ này. Bố cục đã được chỉnh thêm sau khi vẽ. Sơ đồ vẫn còn chỗ chưa xử lý: ứng viên rút lui trong lúc IT đang chuẩn bị, và số lần thương lượng chưa bị giới hạn.*

Kết quả review là gợi ý để bạn mang đi xác nhận. Nó không thay được buổi rà soát với người đang vận hành quy trình.

## Skill này dành cho ai?

- **Business Analyst:** bạn vừa phỏng vấn stakeholder xong, ghi chú còn lộn xộn. Skill giúp bạn có bản nháp để mang đi xác nhận lại.
- **Product Owner, Product Manager:** trước khi viết user story, bạn cần nhìn ra cả luồng nghiệp vụ, ai tham gia và chỗ nào dễ sót ngoại lệ.
- **Trưởng bộ phận, người vận hành quy trình:** bạn hiểu công việc rất rõ nhưng không rành BPMN. Bạn chỉ cần viết ra cách mọi người đang làm.
- **Tester, QA:** sơ đồ cho thấy các nhánh rẽ, từ đó bạn dễ liệt kê tình huống cần kiểm thử.
- **Người mới học BA:** bạn thử mô tả một quy trình quen thuộc, rồi xem nó được thể hiện bằng ký hiệu BPMN ra sao. Nhớ đối chiếu lại, vì skill vẫn có lúc chọn sai ký hiệu.

Nói chung, nếu công việc của bạn cần trả lời câu hỏi "ai làm gì, rồi chuyện gì xảy ra tiếp theo" thì bạn có thể dùng thử.

## Bắt đầu trong 3 phút

1. Cài skill theo hướng dẫn bên dưới.
2. Mở một phiên chat mới và mô tả một quy trình bạn hiểu rõ: ai tham gia, bắt đầu từ đâu, rẽ nhánh chỗ nào và kết thúc ra sao.
3. Trả lời các câu hỏi, chốt pool và lane, xem bản preview, rồi chọn những lỗ hổng cần sửa.
4. Mở file `.review.html` và đi lại sơ đồ cùng người đang vận hành quy trình.

**Mẹo:** bạn nên bắt đầu với quy trình nhỏ, khoảng 5 đến 10 bước. Khi luồng chính đã đúng thì mới thêm các trường hợp ngoại lệ.

## BPMN khó, nên rất cần bạn góp ý

Vẽ BPMN cho đúng cần luyện tập, kể cả với BA lâu năm. BPMN có nhiều ký hiệu và nhiều luật, và cùng một nghiệp vụ thường có vài cách mô hình hóa hợp lý. Skill này sẽ có lúc sai: chọn nhầm ký hiệu, bỏ sót luồng ngoại lệ hoặc xếp sơ đồ chưa đẹp. Bạn hãy coi kết quả là bản nháp đầu tiên và tự rà lại.

Gặp chỗ sai, bạn [mở một issue](https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler/issues) giúp mình. Góp ý hữu ích nhất gồm ba phần: bạn đã yêu cầu gì, skill trả về gì và bạn mong đợi gì. Issue là công khai, nên hãy xóa dữ liệu mật và thông tin cá nhân trước khi gửi.

## Bạn nhận được gì

| Định dạng | Mở bằng | Dùng khi |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | cần file BPMN chuẩn để chỉnh tiếp |
| `.drawio` | [draw.io](https://app.diagrams.net) | cần sửa hình rồi dán vào tài liệu |
| `.svg` | trình duyệt | cần xem nhanh hoặc chèn ảnh |
| `.review.html` | trình duyệt | cần xem sơ đồ và kết quả kiểm tra chuẩn OMG |

Sơ đồ vẽ được theo hướng ngang hoặc dọc, có pool, lane, sequence flow, message flow và boundary event.

Trang `.review.html` hiển thị sơ đồ cùng kết quả kiểm tra:

![Sơ đồ quy trình xin nghỉ phép và kết quả kiểm tra chuẩn OMG](docs/preview.png)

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

Script không kết nối mạng khi sinh sơ đồ. Có hai trường hợp cần mạng: tải bộ XSD ở lần kiểm tra đầu tiên, và nạp thư viện hiển thị khi mở trang `.review.html`.

Ngày 28/12/2026, tác giả đã tự rà bảo mật với sự hỗ trợ của AI và không phát hiện vấn đề nào trong các hạng mục đã kiểm. Đây không phải đánh giá độc lập của bên thứ ba. Danh sách hạng mục và cách tự kiểm lại có trong [SECURITY.md](SECURITY.md).

## Giấy phép

Dự án dùng giấy phép trong file [LICENSE](LICENSE). Khi phân phối lại, bạn cần ghi công tác giả **Phúc NT / BA Zone**.
