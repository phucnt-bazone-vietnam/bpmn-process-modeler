# BPMN Process Modeler · BA Zone

[English](README.md) · **Tiếng Việt**

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB)
![BPMN 2.0](https://img.shields.io/badge/BPMN-2.0-0B7285)
![Agent Skill](https://img.shields.io/badge/Agent-Skill-6741D9)
[![Giấy phép: BA Zone Community 1.0](https://img.shields.io/badge/License-BA_Zone_Community_1.0-C2410C)](LICENSE)

**Bạn mô tả nghiệp vụ bằng lời và nhận lại sơ đồ BPMN 2.0 vẫn chỉnh sửa được.**

`bpmn-assistant` là một agent skill cho Claude. Skill hỏi lại những chỗ còn mơ hồ, chốt pool và lane với bạn, cho xem trước sơ đồ, chỉ ra các lỗ hổng nghiệp vụ rồi mới xuất file.

Skill miễn phí của **Phúc NT** · [BA Zone](https://bazone.org), cộng đồng Business Analyst và Product Owner Việt Nam.

[![Một đoạn sơ đồ BPMN quy trình tuyển dụng: duyệt đề xuất, ứng viên phản hồi Offer và thương lượng](docs/sample-hero.png)](docs/sample-recruitment.png)

*Trích đoạn giai đoạn Offer và Onboarding của một quy trình tuyển dụng. Bố cục đã được chỉnh tay, nên bản đầu tiên skill xuất ra sẽ đơn giản hơn. Bạn có thể xem [cả giai đoạn](docs/sample-recruitment.png) hoặc [toàn bộ quy trình](docs/sample-recruitment-full.png).*

## Mục lục

- [Bắt đầu nhanh](#bắt-đầu-nhanh)
- [Cách skill làm việc](#cách-skill-làm-việc)
- [Rà soát lỗ hổng nghiệp vụ](#rà-soát-lỗ-hổng-nghiệp-vụ)
- [Skill dành cho ai](#skill-dành-cho-ai)
- [File xuất ra](#file-xuất-ra)
- [Tự chạy script](#tự-chạy-script)
- [Giới hạn hiện tại](#giới-hạn-hiện-tại)
- [Bảo mật](#bảo-mật)
- [Góp ý](#góp-ý)
- [Giấy phép](#giấy-phép)

## Bắt đầu nhanh

### 1. Cài đặt

Máy bạn cần Python 3.8 trở lên. Việc sinh sơ đồ không cần thư viện ngoài, riêng bước kiểm XSD cần thêm `lxml` (`pip install lxml`). Bạn hãy cài đủ cả thư mục vì skill cần tất cả các file trong đó.

**Claude Code trên macOS hoặc Linux:**

```bash
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler ~/.claude/skills/bpmn-assistant
```

**Claude Code trên Windows (PowerShell):**

```powershell
git clone https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler "$HOME\.claude\skills\bpmn-assistant"
```

**Claude.ai:** bạn tải file [`dist/bpmn-assistant.skill`](dist/bpmn-assistant.skill), rồi upload ở phần quản lý Skills trong Settings.

### 2. Mô tả một quy trình

Bạn mở một phiên chat mới và thử câu này:

> Vẽ quy trình xin nghỉ phép: nhân viên gửi đơn, quản lý duyệt. Nếu được duyệt thì nhân sự cập nhật số ngày phép, nếu không thì báo lại cho nhân viên.

### 3. Xem lại kết quả

Bạn trả lời các câu hỏi, chốt pool và lane, xem bản preview rồi chọn những lỗ hổng cần sửa. Sau đó bạn mở file `.review.html` và đi lại sơ đồ cùng người đang vận hành quy trình.

Lần đầu, bạn nên chọn một quy trình nhỏ khoảng 5 đến 10 bước. Khi luồng chính đã đúng thì mới thêm các trường hợp ngoại lệ.

## Cách skill làm việc

Bạn cứ viết như đang nhắn cho đồng nghiệp: ai làm việc gì, chỗ nào phải quyết định, khi nào thì xong. Bạn không cần thuộc hết ký hiệu BPMN mới bắt đầu được.

1. **Làm rõ.** Skill hỏi những chỗ còn thiếu, chẳng hạn đơn bị từ chối thì làm gì tiếp, hay bước này do bộ phận nào phụ trách.
2. **Chốt vai trò.** Bạn xác nhận các pool và lane.
3. **Xem trước.** Bạn thấy sơ đồ trước khi skill xuất file chính thức.
4. **Rà soát.** Skill tìm lỗ hổng nghiệp vụ và bạn quyết định sửa mục nào.
5. **Xuất file.** Bạn nhận các file vẫn chỉnh sửa được.

Những câu skill hỏi lại thường trúng vào chỗ yêu cầu còn thiếu, nên bạn có thể mang luôn chúng đi hỏi stakeholder.

## Rà soát lỗ hổng nghiệp vụ

Một sơ đồ đúng chuẩn BPMN vẫn có thể sai nghiệp vụ. Skill đi lại từng nhánh và tìm những chỗ quy trình có thể treo, dừng sớm hoặc bỏ sót trường hợp. Bạn cũng có thể gửi một sơ đồ có sẵn và nhờ skill "review lại luồng BPMN".

Skill soát theo [danh sách 10 câu hỏi](references/gap-review.md), ví dụ:

- Ứng viên, khách hàng hoặc đối tác không trả lời thì quy trình đi đâu?
- Một đơn hoặc một hồ sơ bị loại thì những cái còn lại có được xử lý tiếp không?
- Vòng lặp nào chưa có điểm dừng?
- Ai đó hủy giữa chừng thì việc đã làm được thu hồi ra sao?

Với mỗi lỗ hổng, skill nêu vị trí trên sơ đồ, tình huống gây lỗi, đề xuất sửa và câu cần hỏi stakeholder. Skill không tự đặt ra chính sách như số ngày chờ hay số lần thương lượng.

### Ví dụ

Với sơ đồ Offer và Onboarding ở trên, skill chỉ ra ba lỗ hổng nghiêm trọng:

| Lỗ hổng | Cách sửa |
|---|---|
| Ứng viên im lặng thì quy trình đứng mãi | Thêm nhánh quá hạn 5 ngày ở ba điểm chờ |
| Director không duyệt mức lương mới thì ứng viên bị loại | Gửi lại Offer cũ nếu đã từng gửi |
| Ứng viên rút lui nhưng không có đường xử lý | Thêm nhánh rút lui, thu hồi tài khoản và thiết bị, báo Hiring Manager |

![Sơ đồ BPMN Offer và Onboarding sau khi sửa theo kết quả rà soát](docs/sample-offer-onboarding-reviewed.png)

*Bản đã sửa. Mốc 5 ngày và việc giữ Offer cũ là quyết định của người dùng, còn bố cục được chỉnh tay. Sơ đồ còn hai chỗ chưa xử lý: ứng viên rút lui trong lúc IT đang chuẩn bị, và số lần thương lượng chưa bị giới hạn.*

Bạn hãy coi kết quả rà soát là những câu hỏi cần xác nhận. Nó không thay được buổi làm việc với người đang vận hành quy trình.

## Skill dành cho ai

| Nếu bạn là | Skill giúp bạn |
|---|---|
| Business Analyst | biến ghi chú phỏng vấn lộn xộn thành bản nháp để mang đi xác nhận |
| Product Owner, Product Manager | nhìn ra luồng, vai trò và ngoại lệ dễ sót trước khi viết user story |
| Trưởng bộ phận, người vận hành quy trình | ghi lại cách mọi người đang làm mà chưa cần học BPMN |
| Tester, QA | liệt kê tình huống kiểm thử từ các nhánh rẽ |
| Người mới học BA | xem một quy trình quen thuộc được thể hiện bằng BPMN (nhớ đối chiếu lại vì skill có lúc chọn sai ký hiệu) |

## File xuất ra

| Định dạng | Mở bằng | Dùng khi |
|---|---|---|
| `.bpmn` | Camunda Modeler, [demo.bpmn.io](https://demo.bpmn.io) | cần file BPMN chuẩn để chỉnh tiếp |
| `.drawio` | [draw.io](https://app.diagrams.net) | cần sửa hình rồi đưa vào tài liệu |
| `.svg` | trình duyệt | cần xem nhanh hoặc chèn ảnh |
| `.review.html` | trình duyệt | cần xem sơ đồ và kết quả kiểm tra |

Sơ đồ vẽ được theo hướng ngang hoặc dọc, có pool, lane, sequence flow, message flow và boundary event.

### Trang kiểm tra

![Sơ đồ quy trình xin nghỉ phép và kết quả kiểm tra](docs/preview.png)

Trang này báo bốn mục:

1. Cấu trúc XML theo XSD của OMG BPMN 2.0.
2. Một phần luật mô hình hóa của BPMN 2.0, ví dụ điểm đầu cuối của message flow hoặc task thiếu luồng đi ra.
3. Trình đọc bpmn.io có mở được file hay không.
4. Lỗi bố cục như nhãn đè nhau (mục này không thuộc chuẩn OMG).

Kết quả "Đạt" không phải chứng nhận của OMG, và cũng không cho biết quy trình có đúng với nghiệp vụ của bạn hay không.

## Tự chạy script

Bạn chạy các lệnh sau trong thư mục skill:

```bash
python scripts/build_bpmn.py examples/xin-nghi-phep.json leave.bpmn
python scripts/build_bpmn.py examples/xin-nghi-phep.json leave.drawio --format drawio --orientation vertical
python scripts/review_bpmn.py leave.bpmn leave.review.html --download-xsd
```

Cấu trúc file JSON đầu vào được mô tả trong [`references/spec-schema.md`](references/spec-schema.md).

```
bpmn-process-modeler/
├── SKILL.md                  # cách skill làm việc
├── scripts/build_bpmn.py     # sinh .bpmn / .drawio / .svg
├── scripts/review_bpmn.py    # kiểm tra file và tạo trang kiểm tra
├── references/               # nguyên tắc mô hình hóa, danh sách lỗ hổng, cấu trúc JSON
├── examples/                 # file JSON mẫu
├── docs/                     # ảnh minh họa
└── dist/                     # gói .skill để upload
```

## Giới hạn hiện tại

- Hướng dẫn của skill, trang kiểm tra và thông báo lỗi đều viết bằng tiếng Việt.
- Mỗi bước chiếm một cột theo thứ tự liệt kê, nên sơ đồ nhiều nhánh có thể bị rộng.
- Với quy trình phức tạp, một số đường nối vẫn cắt nhau.
- Sub-process chỉ vẽ được ở dạng thu gọn.
- File `.drawio` và `.svg` không có biểu tượng riêng cho từng loại task.
- Tùy chọn `--flavor camunda` chỉ khai báo file là Camunda 8. Bạn vẫn phải cấu hình job type, form và biểu thức trước khi deploy.

## Bảo mật

Script không kết nối mạng khi sinh sơ đồ. [SECURITY.md](SECURITY.md) mô tả hai trường hợp cần mạng, lần tự rà soát gần nhất và cách bạn tự kiểm lại.

## Góp ý

BPMN khó, kể cả với BA lâu năm, và skill này vẫn đang được cải thiện. Skill có thể chọn nhầm ký hiệu, bỏ sót luồng ngoại lệ hoặc xếp sơ đồ chưa đẹp, nên bạn hãy coi kết quả là bản nháp đầu tiên.

Gặp chỗ sai, bạn [mở một issue](https://github.com/phucnt-bazone-vietnam/bpmn-process-modeler/issues) giúp mình, kèm ba ý: bạn đã yêu cầu gì, skill trả về gì và bạn mong đợi gì. Issue là công khai, nên bạn hãy xóa dữ liệu mật và thông tin cá nhân trước khi gửi. Nếu cần hỗ trợ, bạn [nhắn tin cho page BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).

## Giấy phép

Skill được phát hành theo [BA Zone Community License 1.0](LICENSE). Tóm tắt:

- **Bạn được** dùng miễn phí, kể cả trong công việc có thu phí, sửa để dùng cho bản thân hoặc nội bộ tổ chức, và chia sẻ miễn phí nếu giữ nguyên giấy phép, tên tác giả và đường dẫn bản gốc.
- **Nếu chưa có văn bản đồng ý của tác giả, bạn không được** bán, đưa vào khóa học, sản phẩm hoặc dịch vụ trả phí, phát hành như sản phẩm của người khác hoặc xóa tên tác giả.

Nội dung đầy đủ trong file [LICENSE](LICENSE) là căn cứ chính thức. Nếu bạn phải trả tiền để có skill này, hãy [báo cho BA Zone](https://www.facebook.com/congdongbusinessanalyst.vietnam.bazone).
