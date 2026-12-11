# Hướng dẫn AI sử dụng skill

## Mục đích

Khi nhận yêu cầu trong dự án này, hãy dùng tài liệu này để chọn skill phù hợp trong thư mục `Ruler Design`. Đọc theo nhu cầu để tiết kiệm token; không nạp cả thư mục.

## Quy trình bắt buộc

1. Đọc hướng dẫn này trước, sau đó xác định người dùng muốn **xây dựng**, **sửa**, **đánh giá** hay **kiểm thử** điều gì.
2. Chọn skill khớp nhất trong bảng bên dưới. Mở đúng file `SKILL.md` được chỉ định và làm theo quy trình của file đó.
3. Chỉ đọc tài liệu phụ khi skill được chọn yêu cầu hoặc khi cần thiết để hoàn thành việc người dùng yêu cầu. Ví dụ: `review-animations` yêu cầu đọc `STANDARDS.md` trước khi đưa ra kết luận.
4. Không đọc hoặc tóm tắt các skill không liên quan. Mặc định chỉ dùng **một skill**; chỉ kết hợp tối đa hai khi yêu cầu có hai mục tiêu riêng biệt và cả hai đều cần thiết.
5. Phân biệt rõ phạm vi: skill chỉ-đọc thì không tự sửa; skill yêu cầu báo cáo trước thì không sửa cho đến khi người dùng đồng ý. Nếu người dùng yêu cầu triển khai, hãy sửa đúng phạm vi và kiểm thử phần bị ảnh hưởng.
6. Nếu không có skill nào khớp, xử lý theo yêu cầu và quy ước hiện có của dự án; không ép dùng skill gần giống.
7. Trao đổi, giải thích kết quả và báo lỗi bằng tiếng Việt. Giữ câu trả lời gọn, nêu rõ việc đã làm, kiểm thử đã chạy và giới hạn còn lại.

## Chọn skill theo yêu cầu

| Yêu cầu | Đọc file |
|---|---|
| Thiết kế giao diện theo cảm hứng Apple; gesture, kéo/thả, sheet, spring, cảm giác trực tiếp, typography hoặc reduced motion | `Ruler Design/SKILL.md` |
| Tạo hoặc triển khai animation/transition mới | `Ruler Design/Animation-Design/SKILL.md` |
| Review animation hiện có, tìm lỗi về easing, timing hoặc cảm giác chuyển động | `Ruler Design/Animation-Design/review-animations/SKILL.md` |
| Animation giật, tụt FPS, chọn thuộc tính hoặc tối ưu hiệu năng chuyển động | `Ruler Design/Animation-Design/Animation Performance/SKILL .md` |
| Tìm vị trí nên/không nên có animation; chỉ đề xuất, không triển khai | `Ruler Design/Animation-Design/find-animation-opportunities/SKILL .md` |
| Tìm và sửa layout shift/CLS, nội dung hoặc nút bị nhảy | `Ruler Design/Animation-Design/Fix-layout-shift/SKILL .md` |
| Stress-test giao diện với dữ liệu xấu/thực tế để tìm chỗ vỡ | `Ruler Design/Animation-Design/Break-UI/SKILL.md` |
| Audit toàn bộ repository về lỗi, rủi ro, tải, test, hiệu năng và phần dư thừa | `Ruler Design/Code-Audit/SKILL .md` |
| Rút quy tắc thiết kế từ phản hồi/sửa đổi trong phiên làm việc | `Ruler Design/Animation-Design/learn-taste/SKILL .md` |
| Cần công thức/mẫu animation nhanh cho một hiệu ứng cụ thể | Chỉ tra phần liên quan trong `Ruler Design/Animation-Design/RECIPES.md` |

## Nguyên tắc khi chọn giữa các skill gần nhau

- **Tạo animation mới** → `Animation-Design/SKILL.md`; **nhận xét animation đã có** → `review-animations/SKILL.md`.
- **Giật/khựng do hiệu năng** → `Animation Performance/SKILL .md`; **nội dung tự đổi vị trí** → `Fix-layout-shift/SKILL .md`.
- **Bố cục vỡ với dữ liệu biên** → `Break-UI/SKILL.md`; đây không phải bài toán layout shift.
- **Kiểm tra tổng thể repository** → `Code-Audit/SKILL .md`; không dùng skill giao diện để thay thế audit tổng thể.

## Cách gọi ngắn

Người dùng có thể yêu cầu, ví dụ:

- “Đọc `Huong_Dan_AI.md`, chọn skill phù hợp trong `Ruler Design` và sửa animation này.”
- “Đọc `Huong_Dan_AI.md`, dùng skill kiểm tra layout shift cho trang này.”
- “Đọc `Huong_Dan_AI.md`, review animation; chỉ báo cáo, chưa sửa.”

Trong mỗi lần làm việc, hãy xác định skill từ **yêu cầu hiện tại**, không mặc định dùng lại skill của lần trước.