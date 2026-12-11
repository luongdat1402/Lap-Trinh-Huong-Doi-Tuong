# Tổng hợp chỉnh sửa & nâng cấp Giao diện Hệ thống

Tài liệu tổng hợp toàn bộ các điểm chỉnh sửa đã thống nhất cho **Trang chủ công khai (Guest)**, **Thanh điều hướng đa vai trò**, và ba phân hệ **Giảng viên (`TEACHER`)**, **Học viên (`STUDENT`)**, **Quản trị viên (`ADMIN`)** trong đề tài **Quản lý Trung tâm Tiếng Anh (OOP)**, đảm bảo phân tách rõ quyền hạn từng vai trò và giữ nguyên cấu trúc frontend hiện tại (chưa triển khai backend/database).

## Phần 0: Trang chủ công khai (Guest) & Thanh điều hướng đa vai trò

### 1. Trải nghiệm mở đầu có chiều sâu (Không ép đăng nhập ngay)

* **Vào trang thấy ngay tổng thể hệ thống:** Khi người dùng mới truy cập website, giao diện hiển thị ngay trang chủ trực quan mang lại chiều sâu học tập thay vì bắt đăng nhập ngay từ đầu.

* **Cho phép học thử có giới hạn ở chế độ khách:** Khách có thể xem lộ trình, khóa học, kho tài liệu/bài tập mẫu, theo dõi cây/tiến độ mẫu (*Hạt giống tiến độ*) và học thử bài đầu tiên trước khi quyết định đăng ký hoặc đăng nhập.

* **Giữ thẩm mỹ & bảng màu đồng bộ:** Dùng tông kem nhạt / trắng dịu làm nền chính, xanh rừng đậm làm điểm nhấn cho Hero banner, nút CTA chính và trạng thái đang chọn, kết hợp các thẻ trắng có viền mảnh và đổ bóng nhẹ.

### 2. Menu Dropdown góc phải trên (`Đăng nhập ⌄`)

Khi ở chế độ khách, bấm vào nút/dropdown **`Đăng nhập ⌄`** ở góc phải trên để mở bảng điều khiển thả xuống gồm:

* **Trạng thái phiên khách:** Hiển thị tiêu đề *"Tiến độ chưa được lưu"* và mô tả *"Tài khoản khách chỉ học được bài đầu tiên."*

* **Thẻ nhắc tạo tài khoản:** Khung thông báo *"Chưa có tài khoản?"* gợi ý đăng ký để lưu tiến độ học tập và kết nối với giảng viên.

* **Cụm nút thao tác:** Nút **`Đăng nhập`** và nút **`Đăng ký`** (mở form/modal tương ứng).

* **Khu vực `HIỂN THỊ` tương tác trực tiếp:**

  * **Cỡ chữ:** Chọn nhanh `Nhỏ` | `Vừa` | `Lớn`.

  * **Giao diện:** Chọn nhanh `Sáng` | `Tối` | `Theo máy`.

  * **Ngôn ngữ:** Chọn nhanh `Tiếng Việt` | `English`.

  * Các tùy chọn hiển thị này được lưu đồng bộ để giữ xuyên suốt khi chuyển đổi giữa các màn hình và vai trò.

### 3. Thanh điều hướng động theo từng vai trò (Top Navbar)

Giữ số lượng mục ngang gọn gàng (khoảng 4–6 mục) để giao diện thoáng, không xuống dòng, đồng thời điều chỉnh mục điều hướng và cụm tiện ích bên phải khớp từng trạng thái:

* **Chế độ Khách (Guest — mặc định):**

  * Giữa: `Trang chủ` · `Lộ trình học` · `Khóa học` · `Học thử` · `Về chúng tôi`.

  * Phải: Dropdown **`Đăng nhập ⌄`** (bao gồm trạng thái khách, Đăng nhập/Đăng ký và bộ tùy chỉnh *HIỂN THỊ*).

* **Phân hệ Học viên (`STUDENT`):**

  * Giữa: `Tổng quan` · `Lộ trình & Khóa học` · `Bài tập & Luyện tập` · `Thời khóa biểu` · `Thông báo` (kèm badge số tin chưa đọc).

  * Phải: Chip hồ sơ học viên mở nhanh tới *Hồ sơ cá nhân*, *Cài đặt*, *Tùy chọn hiển thị* và *Đăng xuất*.

* **Phân hệ Giảng viên (`TEACHER`):**

  * Giữa: `Tổng quan` · `Lớp & Học viên` · `Tài liệu & Bài tập` · `Thời khóa biểu` · `Lương & Giờ dạy`.

  * Phải: Nút thao tác nhanh gửi thông báo/tài liệu cho lớp + Chip giảng viên chứa *Tùy chọn hiển thị* và *Đăng xuất*.

* **Phân hệ Quản trị viên (`ADMIN`):**

  * Giữa: `Tổng quan` · `Học viên & Tài khoản` · `Khóa học & Giảng viên` · `Thời khóa biểu` · `Thông báo hệ thống`.

  * Phải: Ô tìm kiếm nhanh + Chip Admin chứa *Quỹ lương / Cấu hình* và *Đăng xuất*.

### 4. Luồng Tự đăng ký của Học viên mới (Tự luyện ngay + Chờ Admin duyệt xếp lớp)

* **Tự động đăng nhập & giữ XP học thử:** Khi người dùng hoàn tất form **Đăng ký** từ trang chủ, hệ thống tự sinh mã học viên mới (ví dụ: `HV105`), đăng nhập ngay vào giao diện **Học viên (`STUDENT`)** và bảo toàn điểm XP/tiến độ của bài học thử đầu tiên (nếu có) vào *Hạt giống tiến độ*.

* **Tự luyện ngay, chờ xếp lớp chính thức:**

  * Học viên mới được mở khóa ngay khu vực **Tự luyện** và các chặng học cơ bản để học và tích lũy XP.

  * Ở **Thời khóa biểu** và **Thông báo lớp học**, hiển thị trạng thái *"Chưa ghi danh khóa học chính thức"* kèm thao tác **Chọn khóa học / Gửi yêu cầu xếp lớp** (ví dụ: *IELTS Intensive 6.5+* hoặc *TOEIC Target 750+*).

* **Đồng bộ với Admin & Observer Pattern:** Yêu cầu đăng ký/xếp lớp hiển thị bên phân hệ **Admin**; khi Admin xác nhận và xếp học viên vào khóa học, hệ thống tự gắn học viên làm `Observer` của khóa học (`Course`) để nhận đầy đủ thời khóa biểu, tài liệu, bài tập và thông báo lớp học.

## Phần I: Giao diện Giảng viên (`TEACHER`)

### 1. Màn hình Tổng quan (`Tổng quan`)

#### 1.1. Điều chỉnh phạm vi & dữ liệu hiển thị

* **Đúng vai trò Giảng viên:** Đổi ngữ cảnh sang tổng quan giảng dạy của chính giảng viên đang đăng nhập (`Mr. David Miller`), chỉ hiển thị các lớp/khóa học do giảng viên đó phụ trách (không hiển thị khóa học của giảng viên khác).

* **Loại bỏ chú thích kỹ thuật nhỏ bên dưới các thẻ chỉ số:** Xóa các dòng mô tả phụ dưới các thẻ thống kê (ví dụ: *"Lưu trữ bền vững trong students.csv"*, *"Tính trên toàn bộ học viên"*, *"Từ ngân hàng câu hỏi JSON"*, *"Bao gồm phụ cấp +10% vượt mốc 40 giờ"*) để giao diện gọn gàng, tập trung vào nhãn và số liệu chính.

* **Chuyển vị trí hiển thị giá khóa học:** Bỏ mức tiền (`6,500,000 VND`, `4,200,000 VND`) khỏi thẻ khóa học ở màn hình *Tổng quan* và chuyển sang hiển thị/sử dụng trong mục **Lương & Giờ dạy**.

#### 1.2. Nâng cấp bảng `Lịch học trong tuần`

* **Giữ nguyên nút `Quản lý lịch`** ở góc phải khung *Lịch học trong tuần*.

* **Phân biệt hình thức học:** Bổ sung nhãn phân loại rõ buổi học trực tiếp (**Offline**) và buổi học trực tuyến (**Online**) để gắn với nghiệp vụ gửi tài liệu/bài tập khi giảng viên dạy online.

* **Sắp xếp lại thứ tự thời gian:** Sắp xếp các ca học trong cùng một ngày theo thứ tự thời gian tăng dần (ví dụ: đưa ca `Monday 12:00 - 15:00` lên trước ca `Monday 19:00 - 20:30`).

### 2. Màn hình Quản lý Học viên (`Học viên`)

* **Chuyển đúng vai trò quản lý danh sách:** Đưa bảng **Danh sách Học viên** (tổng hợp danh sách các học viên thuộc các lớp/khóa học mà giảng viên phụ trách) về đúng phân hệ **Giảng viên** thay vì đặt nhầm ở giao diện học viên.

* **Thông tin theo dõi:** Hiển thị mã học viên, họ tên, thông tin liên hệ, số buổi chuyên cần và điểm trung bình bài tập/quiz của từng học viên trong lớp; cho phép bấm vào từng dòng để xem chi tiết tiến độ học tập.

### 3. Màn hình Lương & Giờ dạy (`Lương & Giờ dạy`)

* **Tích hợp giá khóa học:** Đưa mức phí/đơn giá của từng khóa học (được chuyển từ trang *Tổng quan* sang) vào khu vực tính lương để làm căn cứ tham chiếu hoặc tính toán theo từng lớp giảng viên phụ trách.

* **Thống nhất đơn vị tiền tệ:** Đồng bộ cách hiển thị đơn vị tiền tệ trên toàn bảng (dùng thống nhất `đ` hoặc `VND` giữa cột đơn giá/giờ và cột lương thực nhận).

* **Bổ sung chi tiết & kiểm soát chấm công:**

  * Bổ sung dấu hiệu trực quan (icon/hiệu ứng hover) để người dùng nhận biết có thể bấm vào từng giảng viên xem chi tiết công thức bóc tách lương định mức (`40h/tháng`) và lương vượt định mức (`+10%`).

  * Bổ sung bộ lọc theo kỳ lương (Tháng/Năm), trạng thái chi trả và lịch sử/thao tác điều chỉnh giờ dạy (trừ/sửa khi bấm nhầm `+ Cộng giờ`).

* **Giữ nguyên luồng cốt lõi hiện tại:** Duy trì bảng chấm công giờ dạy, hiển thị định mức chuẩn (`40h/tháng`), trạng thái vượt định mức (`+10%`), lương thực nhận và thao tác `+ Cộng giờ`.

### 4. Màn hình Phát thông báo & Nhật ký Observer (`Thông báo lớp học`)

* **Minh họa cơ chế đăng ký của Observer Pattern:** Cho phép xem danh sách học viên (`Observers`) đang đăng ký theo dõi khóa học (`Subject`) và hỗ trợ thao tác đăng ký/hủy đăng ký (`subscribe` / `unsubscribe`) để minh họa tính động của mẫu thiết kế.

* **Form nhập liệu động theo từng loại thông báo:**

  * Chuyển ô nhập nội dung sang dạng nhiều dòng (`textarea`) để dễ soạn và đọc thông báo dài.

  * Hiển thị thêm các trường thông tin ngữ cảnh tương ứng khi chọn loại thông báo (ví dụ: **Ngày/Giờ/Phòng hoặc Link học** khi chọn *Cập nhật lịch học*; **Tên bài tập/Chủ đề/Hạn nộp** khi chọn *Mở bài tập trắc nghiệm mới*).

* **Nâng cấp khu vực `Nhật ký phân phối Observer`:**

  * Phân biệt rõ loại sự kiện bằng nhãn màu (badge) và hiển thị trạng thái gửi/đọc (`Đã gửi` / `Chưa đọc`) của từng học viên.

  * Bổ sung bộ lọc nhật ký (theo khóa học, loại thông báo hoặc tên/mã học viên) và nút xóa/làm sạch nhật ký phục vụ khi demo nhiều lần.

### 5. Chuyển đổi mục `Thi trắc nghiệm` thành `Tài liệu & Bài tập`

Thay thế mục **Thi trắc nghiệm** trên thanh điều hướng bên trái bằng mục **Tài liệu & Bài tập**, chia thành 2 phân mục rõ ràng:

#### 5.1. Mục `Tài liệu` (Kho lưu trữ & Phát tài liệu)

* **Tải tài liệu từ máy lên kho lưu trữ:** Giảng viên chọn file từ máy tính, nhập tiêu đề/mô tả và lưu vào kho dữ liệu tài liệu riêng của giảng viên trên hệ thống.

* **Phát tài liệu cho lớp (đặc biệt trong các buổi học Online):** Giảng viên chọn tài liệu đã lưu trong kho và gửi tới khóa học/lớp học đang phụ trách.

* **Quản lý danh sách tài liệu đã tải lên:** Hiển thị tên file/tiêu đề, khóa học đã gửi, ngày tải lên và thao tác gửi lại hoặc xóa khỏi kho.

* **Đồng bộ thông báo qua Observer Pattern:** Khi giảng viên gửi tài liệu cho lớp, khóa học (`Subject`) tự động đẩy thông báo kèm tài liệu đính kèm tới toàn bộ học viên (`Observers`) thuộc lớp đó để hiển thị bên giao diện học viên.

#### 5.2. Màn hình `Bài tập` (Theo dõi tiến độ, điểm số & Khóa bài)

* **Danh sách bài tập đã giao:** Hiển thị tên bài tập, khóa học áp dụng, hạn nộp (deadline) và trạng thái (`Đang mở` / `Đã khóa`).

* **Theo dõi chi tiết học viên:** Xem danh sách học viên của lớp kèm:

  * **Trạng thái làm bài:** Phân biệt rõ học viên **Đã làm / Đã nộp** (kèm thời gian nộp) và **Chưa làm / Chưa nộp**.

  * **Điểm số:** Hiển thị điểm của từng học viên đã hoàn thành bài tập (hoặc trạng thái chưa có điểm nếu chưa nộp).

* **Nút `Khóa bài tập`:** Cho phép giảng viên khóa bài tập khi đã hết hạn làm bài để ngừng tiếp nhận bài nộp mới (có xác nhận trước khi khóa và cập nhật trạng thái tương ứng sang phía học viên).

### 6. Màn hình Thời khóa biểu (`Thời khóa biểu & Kiểm tra Xung đột`)

#### 6.1. Tính năng `Thay đổi` lịch dạy đột xuất

* **Vị trí nút thao tác:** Khi giảng viên bấm vào một ca học bất kỳ để mở ngăn kéo chi tiết bên phải, bổ sung nút nhỏ tên **`Thay đổi`** nằm ngang hàng với tiêu đề thông tin ca học.

* **Chỉnh sửa ngày/giờ dạy:** Cho phép giảng viên chọn lại **Thứ / Ngày học**, **Khung giờ** mới (cùng phòng học và lý do đổi lịch nếu cần) khi có việc bận đột xuất.

* **Kiểm tra xung đột tự động:** Khi lưu thay đổi, hệ thống chạy thuật toán kiểm tra trùng phòng học và trùng giờ đứng lớp của giảng viên; nếu phát hiện xung đột sẽ cảnh báo và chặn lưu cho đến khi chọn khung giờ/phòng hợp lệ.

#### 6.2. Đồng bộ tự động sang phía Học viên (`Observer Pattern`)

* Ngay sau khi giảng viên lưu thay đổi lịch dạy thành công:

  1. Dữ liệu ca học trên bảng thời khóa biểu và ngăn kéo chi tiết được cập nhật sang ngày/giờ mới.

  2. Khóa học (`Subject`) tự động phát thông báo loại **`Cập nhật lịch học`** tới toàn bộ học viên (`Observers`) thuộc lớp đó, nêu rõ thông tin buổi học đã thay đổi so với lịch ban đầu và ghi nhận vào *Nhật ký phân phối Observer*.

  3. Giao diện phía học viên hiển thị thông báo thay đổi lịch và đồng bộ thời khóa biểu mới.

## Phần II: Giao diện Học viên (`STUDENT`)

### 1. Màn hình Hồ sơ học tập (`Hồ sơ học tập`)

* **Loại bỏ khung `Danh sách Học viên`:** Vì đây là tài khoản cá nhân của từng học viên (`Nguyen Van An`), không hiển thị bảng danh sách kiểu quản lý lớp (`Danh sách Học viên · 1 hồ sơ`) và không dùng câu hướng dẫn *"Bấm vào từng dòng học viên..."*.

* **Hiển thị trực tiếp thẻ Hồ sơ cá nhân của học viên:**

  * Hiển thị thông tin định danh của chính học viên đang đăng nhập (`Mã HV`, `Họ tên`, `Email`, `Số điện thoại`, `Khóa học đang theo học`).

  * Hiển thị các chỉ số học tập cá nhân trực quan ngay trên màn hình gồm **Số buổi chuyên cần** và **Điểm trung bình (ĐTB Quiz / Bài tập)**.

* **Chi tiết kết quả học tập & Hộp thư Observer:** Hiển thị trực tiếp (hoặc mở ngăn chi tiết) biểu đồ/bảng điểm từng bài đã làm cùng hộp thư thông báo cá nhân nhận được từ các khóa học đang đăng ký (`IObserver`).

### 2. Màn hình Thông báo lớp học (`Thông báo lớp học`)

* **Điều chỉnh tiêu đề & bố cục đúng vai trò người nhận (`STUDENT`):**

  * Đổi tiêu đề trang từ *"Phát thông báo & Nhật ký Observer"* thành **`Thông báo lớp học`** (giữ tiêu đề khung bên trong là **`Hộp thư thông báo của bạn`**).

  * Loại bỏ dòng chú thích kỹ thuật *"Course (ISubject) tự động đẩy thông báo tới toàn bộ Student (IObserver) đang theo học."* và badge *"Observer Pattern Live"* để giao diện tự nhiên, đúng góc nhìn học viên.

  * Thay thông tin lặp lại tên học viên nhận (`Nguyen Van An (HV101)`) ở tiêu đề mỗi thẻ tin bằng **Tên khóa học + Giảng viên gửi** (ví dụ: `IELTS Intensive 6.5+ · Mr. David Miller`), kèm **nhãn loại thông báo** (*Tài liệu mới*, *Bài tập mới*, *Thay đổi lịch học*, *Thông báo chung*) và thời gian nhận.

* **Đồng bộ nội dung & thao tác trực tiếp theo từng loại thông báo từ Giảng viên:**

  * **Thông báo tài liệu mới:** Khi giảng viên tải và gửi tài liệu từ kho `Tài liệu & Bài tập` (đặc biệt trong các buổi học Online), bản tin hiển thị tên tệp tài liệu đính kèm cùng **nút xem/tải trực tiếp tài liệu**.

  * **Thông báo bài tập mới & trạng thái khóa bài:** Hiển thị tên bài tập, hạn nộp và nút mở trang làm bài; tự động cập nhật hiển thị trạng thái **`Đã khóa / Hết hạn nộp`** và vô hiệu hóa thao tác nộp khi giảng viên bấm *Khóa bài tập*.

  * **Thông báo thay đổi lịch học:** Khi giảng viên sử dụng nút `Thay đổi` ở *Thời khóa biểu*, bản tin tự động hiển thị rõ **so sánh lịch học cũ và lịch học mới** (ngày/thứ, khung giờ, phòng học và lý do thay đổi nếu có) để học viên nắm bắt kịp thời.

  * **Thông báo chung:** Hiển thị các nhắc nhở học tập từ giảng viên.

* **Quản lý trạng thái đọc & bộ lọc hộp thư:**

  * Hiển thị trạng thái **`Chưa đọc` / `Đã đọc`** và cho phép học viên bấm **Đánh dấu đã đọc** (đồng bộ ngược lại trạng thái trên nhật ký phân phối của hệ thống).

  * Bổ sung **bộ lọc nhanh** theo khóa học và loại thông báo (*Tất cả*, *Lịch học*, *Tài liệu & Bài tập*, *Thông báo chung*).

### 3. Màn hình Thời khóa biểu (`Thời khóa biểu`)

* **Chỉ hiển thị lịch học của các khóa học viên đang đăng ký** (kèm nhãn hình thức **Offline** / **Online** và phòng học/link học).

* **Tự động cập nhật khi giảng viên đổi lịch:** Khi giảng viên dùng tính năng `Thay đổi` ở phân hệ giảng viên, ca học tương ứng bên phía học viên tự động cập nhật sang ngày/giờ mới và có nhãn đánh dấu *"Đã điều chỉnh"* để học viên dễ nhận biết.

### 4. Màn hình Bài tập & Luyện tập trực tuyến (`Bài tập & Luyện tập`)

* **Điều chỉnh tên mục & phân tách nguồn bài tập:**

  * Đổi mục menu `Thi trắc nghiệm` thành **`Bài tập & Luyện tập`** (tiêu đề trang: **`Bài tập của bạn`**), bỏ dòng mô tả kỹ thuật *"Sinh đề ngẫu nhiên từ ngân hàng câu hỏi JSON..."*.

  * Chia làm 2 tab rõ ràng: **Tab 1 — Bài tập giảng viên giao** (mặc định, hiển thị bài tập lớp kèm hạn nộp và trạng thái `Chưa làm` / `Đã nộp` / `Đã khóa`) và **Tab 2 — Tự luyện ngẫu nhiên** (đưa nút *Tạo đề ngẫu nhiên mới* sang đây để học viên tự ôn tập thêm).

* **Không gian làm bài khoa học bố cục 2 cột (phong cách FlashStudy):**

  * **Cột trái (Vùng làm bài chính — \~70%):** Hiển thị thanh tiến độ số câu đã làm, đồng hồ đếm ngược (nếu có), danh sách thẻ câu hỏi rõ nét kèm **nút gắn cờ xem lại (`Review`)** ở từng câu và hỗ trợ chọn nhanh đáp án bằng phím tắt (`1-4` / `A-D`).

  * **Cột phải (Bảng điều hướng câu hỏi — \~30%, cố định khi cuộn):** Lưới ô số câu hỏi (`1`, `2`, `3`...) phân biệt màu trực quan giữa *Chưa làm*, *Đã chọn đáp án* và *Đã gắn cờ xem lại*, kèm nút **`Nộp bài`** (có xác nhận nếu còn câu bỏ trống) và **`Quay lại danh sách`**.

* **Chấm điểm, xem lại bài & đồng bộ trạng thái với Giảng viên:**

  * Ngay sau khi nộp bài, hiển thị điểm số (thang 10), số câu đúng/sai, thời gian làm bài và chế độ xem lại đáp án đúng/sai kèm giải thích.

  * Trạng thái `Đã nộp` và điểm số tự động đồng bộ sang bảng theo dõi của giảng viên; khi giảng viên bấm **`Khóa bài tập`**, bài tập bên phía học viên chuyển sang **`Đã khóa (Hết hạn nộp)`** và khóa thao tác nộp mới.

### 5. Màn hình Cài đặt tài khoản (`Cài đặt`)

Bổ sung mục **Cài đặt** trên thanh điều hướng bên trái (hoặc menu tài khoản) của học viên để học viên sau khi nhận tài khoản do Admin cấp hoặc tự đăng ký có thể tự quản lý thông tin cá nhân và bảo mật:

* **Quản lý thông tin cá nhân:**

  * **Các trường cho phép chỉnh sửa:** Họ và tên, Số điện thoại, Email, Ảnh đại diện (Avatar / chữ viết tắt).

  * **Các trường cố định (chỉ đọc):** Mã học viên (`HV101`), Khóa học đang theo học, Vai trò (`STUDENT`).

* **Đổi mật khẩu đăng nhập:**

  * Gồm 3 trường bắt buộc: **Mật khẩu hiện tại**, **Mật khẩu mới**, **Xác nhận mật khẩu mới** (hỗ trợ nút ẩn/hiện mật khẩu, kiểm tra khớp mật khẩu và độ dài tối thiểu).

  * Cập nhật trực tiếp mật khẩu mới để sử dụng cho các lần đăng nhập tiếp theo ở màn hình đăng nhập (đặc biệt hữu ích sau lần đăng nhập đầu tiên bằng mật khẩu tạm do Admin cấp).

* **Tùy chọn thông báo & giao diện:**

  * Tùy chọn bật/tắt nhận thông báo theo từng nhóm (*Thay đổi lịch học*, *Tài liệu & Bài tập mới*, *Thông báo chung*), giữ đồng bộ giao diện sáng/pastel và nút **`Lưu thay đổi`** có phản hồi xác nhận.

* **Đồng bộ dữ liệu toàn hệ thống:** Khi học viên cập nhật Họ tên, Email hoặc Số điện thoại trong mục *Cài đặt*, thông tin tự động đồng bộ sang thanh bên/chip tài khoản, trang *Hồ sơ học tập* và danh sách hiển thị bên phía Admin/Giảng viên.

## Phần III: Giao diện Quản trị viên (`ADMIN`)

Phân tách rõ quyền hạn của **Admin (`Trần Minh Quân`)** ở cấp **điều hành & quản trị hệ thống**, tránh trùng lặp tác nghiệp đứng lớp của Giảng viên và làm bài của Học viên:

### 1. Màn hình Tổng quan (`Tổng quan Trung tâm`)

* **Loại bỏ chú thích kỹ thuật:** Xóa các dòng mô tả mang tính debug/kỹ thuật (*"Lưu trữ bền vững trong students.csv"*, *"Từ ngân hàng câu hỏi JSON"*, badge *"Observer Subject"*).

* **Bổ sung chỉ số quản trị cấp trung tâm:** Hiển thị **Doanh thu học phí dự kiến** (tổng hợp từ học phí các khóa học và sĩ số đăng ký) đối chiếu với **Tổng quỹ lương giảng viên**, cùng thống kê tổng số khóa học và tổng số giảng viên đang hoạt động.

### 2. Màn hình Quản lý Học viên & Cấp tài khoản (`Học viên`)

* **Loại bỏ thao tác điểm danh của Giảng viên:** Gỡ nút **`+1 Điểm danh`** khỏi danh sách học viên của Admin (nghiệp vụ điểm danh thuộc về Giảng viên); đổi tên nút kỹ thuật *"Lưu học viên vào CSV"* thành **`Thêm học viên`**.

* **Ghi danh khóa học khi tạo mới:** Bổ sung trường chọn **Khóa học đăng ký** trong form thêm học viên để tự động liên kết quan hệ Aggregation (`Course` – `Student`) và đăng ký học viên vào danh sách `Observers` của khóa học đó.

* **Luồng cấp tài khoản đăng nhập cho học viên mới:**

  * Khi Admin tạo hồ sơ học viên mới, hệ thống tự động sinh hoặc cho phép Admin nhập **Tên đăng nhập (Email/Mã HV)** và **Mật khẩu tạm thời (hoặc mật khẩu mặc định)** kèm hộp xác nhận hiển thị thông tin tài khoản và nút **Sao chép nhanh** để bàn giao cho học viên đăng nhập.

  * Bổ sung trạng thái tài khoản (`Đang hoạt động` / `Đã khóa` / `Yêu cầu đổi mật khẩu lần đầu`) và các nút quản trị **Sửa hồ sơ / Đặt lại mật khẩu / Khóa tài khoản** trực tiếp trên bảng danh sách học viên.

* **Duyệt & xếp lớp cho học viên tự đăng ký:** Tiếp nhận danh sách học viên tự đăng ký từ trang chủ (`Tự đăng ký · Chờ xếp lớp`), cho phép Admin gán khóa học chính thức và kích hoạt nhận thông báo lớp học qua Observer.

### 3. Màn hình Quản lý Giảng viên & Lương (`Giảng viên & Lương`)

* **Bổ sung quản lý hồ sơ & phân công giảng viên:** Cho phép Admin thêm mới giảng viên, thiết lập đơn giá/giờ hoặc định mức chuẩn và gán giảng viên phụ trách từng khóa học.

* **Phê duyệt & chốt bảng lương tháng:** Ngoài theo dõi giờ dạy và phụ cấp vượt định mức (`+10%`), Admin có quyền chốt kỳ lương và cập nhật trạng thái thanh toán lương (`Chưa chi trả` / `Đã thanh toán`).

### 4. Màn hình Thông báo toàn hệ thống (`Thông báo lớp học`)

* **Mở rộng phạm vi phát thông báo cấp trung tâm:** Ngoài gửi theo từng khóa học cụ thể, bổ sung tùy chọn gửi thông báo tới **Toàn bộ học viên**, **Toàn bộ giảng viên** hoặc **Toàn hệ thống** (thông báo nghỉ lễ, lịch khai giảng, quy định trung tâm).

* **Giám sát nhật ký tổng hợp:** Hiển thị rõ **người gửi** trên mỗi bản tin (Admin hoặc Giảng viên nào phát tin) để Admin giám sát luồng thông báo chung.

### 5. Màn hình Thời khóa biểu (`Thời khóa biểu & Kiểm tra Xung đột`)

* **Giữ nguyên tính năng `Xếp lịch học mới (ConflictChecker)`:** Admin giữ vai trò lập lịch gốc và kiểm tra xung đột phòng học/giảng viên trên toàn trung tâm.

* **Bổ sung thao tác điều phối trực tiếp:** Thêm nút **Sửa ca học / Xóa ca học** trên từng dòng của bảng *Lịch học hiện hành* để Admin chủ động điều chỉnh phòng học hoặc phân công lại giảng viên khi cần.

### 6. Thay thế mục `Thi trắc nghiệm` bằng `Ngân hàng Đề & Khóa học`

* **Loại bỏ giao diện làm bài thi thử (`Ghi nhận điểm cho học viên (Demo)`):** Chức năng làm bài trắc nghiệm thuộc về phân hệ Học viên, không đặt ở giao diện quản trị của Admin.

* **Thay bằng chức năng quản trị nội dung & chương trình đào tạo:**

  * **Quản lý Khóa học:** Tạo/chỉnh sửa khóa học (`IELTS Intensive 6.5+`, `TOEIC Target 750+`...), thiết lập mức học phí và điều phối giảng viên phụ trách.

  * **Quản trị Ngân hàng câu hỏi:** Thêm, sửa, xóa câu hỏi trắc nghiệm theo từng khóa học/cấp độ để phục vụ hệ thống sinh đề luyện tập.

## Phụ lục: Prompt tạo giao diện dành cho Antigravity

Dưới đây là nội dung prompt hoàn chỉnh dùng để đưa vào **Antigravity** nhằm dựng Trang chủ công khai (Guest Landing Page) kết hợp khung điều hướng đa vai trò và luồng tự đăng ký học viên cho **EC English Center**:

```text
Hãy thiết kế và xây dựng giao diện Trang chủ công khai (Guest Landing Page) kết hợp khung điều hướng đa vai trò và luồng tự đăng ký cho hệ thống quản lý & học tập "EC English Center" bằng HTML, CSS, JavaScript thuần (cấu trúc rõ ràng, dễ mở rộng cho các trang nội bộ sau này).

NGUYÊN TẮC THIẾT KẾ & THẨM MỸ:
- Không bắt đăng nhập ngay khi mở web; giao diện đầu tiên mang lại chiều sâu trực quan, cho phép khách xem lộ trình, khóa học, tài liệu/bài tập mẫu và học thử bài đầu tiên trước khi đăng nhập.
- Giữ bảng màu tinh tế, thoáng đãng: tông kem nhạt / trắng dịu làm nền chính, xanh rừng đậm làm điểm nhấn cho Hero banner, nút CTA chính và trạng thái đang chọn; thẻ nội dung màu trắng có viền mảnh và bóng đổ nhẹ.
- Tiếng Việt có dấu chuẩn xác, phân cấp chữ rõ ràng, giới hạn 4-6 mục ngang trên thanh điều hướng để không bị chật chữ hay xuống dòng.

1. THANH ĐIỀU HƯỚNG ĐỘNG THEO VAI TRÒ (TOP NAVBAR):
- Bên trái: Logo "EC" trong ô bo góc + tên "EC English Center" + dòng phụ theo ngữ cảnh vai trò.
- Ở giữa: Tối đa 5 mục điều hướng ngang theo vai trò hiện tại (có gạch chân/trạng thái active rõ ràng):
  * Khi ở chế độ Khách (Guest - mặc định): "Trang chủ" | "Lộ trình học" | "Khóa học" | "Học thử" | "Về chúng tôi"
  * Khi chuyển sang Học viên (STUDENT): "Tổng quan" | "Lộ trình & Khóa học" | "Bài tập & Luyện tập" | "Thời khóa biểu" | "Thông báo" (kèm badge số tin chưa đọc)
  * Khi chuyển sang Giảng viên (TEACHER): "Tổng quan" | "Lớp & Học viên" | "Tài liệu & Bài tập" | "Thời khóa biểu" | "Lương & Giờ dạy"
  * Khi chuyển sang Quản trị viên (ADMIN): "Tổng quan" | "Học viên & Tài khoản" | "Khóa học & Giảng viên" | "Thời khóa biểu" | "Thông báo hệ thống"
- Bên phải (linh hoạt theo vai trò nhưng giữ sự gọn gàng):
  * Ở chế độ Khách: Nút/Dropdown "Đăng nhập ⌄" mở bảng popover góc phải trên (gồm: trạng thái "Tiến độ chưa được lưu — Tài khoản khách chỉ học được bài đầu tiên", hộp thông báo "Chưa có tài khoản?", cặp nút "Đăng nhập" và "Đăng ký", cùng khu vực "HIỂN THỊ" chỉnh Cỡ chữ [Nhỏ / Vừa / Lớn], Giao diện [Sáng / Tối / Theo máy], Ngôn ngữ [Tiếng Việt / English]).
  * Khi đã đăng nhập: Hiển thị chip người dùng kèm menu thả xuống (tùy chọn hiển thị đồng bộ, liên kết nhanh tới Cài đặt đối với Học viên, nút "Đăng xuất" quay về chế độ Khách) và có thể thêm nút hành động/tìm kiếm nhanh gọn gàng cho Giảng viên hoặc Admin.
- Tích hợp thêm một thanh/bộ chuyển vai trò demo nhỏ gọn ở góc dưới màn hình (hoặc trong modal Đăng nhập) để dễ test nhanh 4 trạng thái: Khách, Học viên, Giảng viên, Admin mà không làm rối Top Navbar.

2. NỘI DUNG TRANG CHỦ CÔNG KHAI (KHI Ở CHẾ ĐỘ KHÁCH):
- Khối Hero Banner bo góc lớn:
  * Tiêu đề chính: "Học theo từng chặng, làm chủ tiếng Anh."
  * Mô tả phụ: "Hệ thống học tập thông minh, lộ trình IELTS & TOEIC cá nhân hóa"
  * Dải 4 chỉ số ngang có vạch ngăn mảnh: "120+" (bài Grammar), "350+" (bài Vocabulary), "CEFR" (A1 - C2), "IELTS & TOEIC" (Lộ trình).
  * Khu vực minh họa trực quan bên phải mô tả hành trình học tập, chứng chỉ và chặng phát triển.
- Khu vực nội dung bên dưới có chiều sâu:
  * Khối "Hạt giống tiến độ": Thẻ tiến độ dạng cây/mầm xanh ("Mỗi bài hoàn thành bổ sung XP cho cây. Cây lớn dần theo tiến độ của toàn bộ khóa học."), hiển thị trạng thái học thử / chưa lưu tiến độ khi chưa đăng nhập.
  * Khối "Lộ trình học tập": Các thẻ chặng như "Chặng 1: Foundation", "Chặng 2: IELTS Intensive", "Chặng 3: TOEIC Target" — cho phép mở bài học thử đầu tiên và hiển thị gợi ý đăng nhập/đăng ký khi bấm vào bài bị khóa.
  * Khối "Kho Tài liệu & Bài tập trực tuyến" & "Đồng bộ tức thời": Các thẻ tài liệu/bài tập mẫu (IELTS Reading, Grammar trắc nghiệm, luyện TOEIC) và khối giới thiệu cơ chế nhận thông báo lịch học, tài liệu, bài tập từ giảng viên.

3. LUỒNG TỰ ĐĂNG KÝ HỌC VIÊN MỚI & TƯƠNG TÁC JAVASCRIPT:
- Đóng/mở dropdown "Đăng nhập ⌄" mượt mà, tự đóng khi click ra ngoài.
- Áp dụng thực tế các tùy chọn Cỡ chữ (Nhỏ / Vừa / Lớn), Giao diện (Sáng / Tối / Theo máy) và Ngôn ngữ (Tiếng Việt / English) lên trang và lưu vào localStorage để đồng bộ xuyên suốt khi chuyển qua lại giữa các chế độ.
- Khi người dùng bấm "Đăng ký" và hoàn tất thông tin: tự động tạo mã học viên mới (VD: HV105), đăng nhập ngay vào giao diện Học viên (STUDENT), bảo toàn điểm XP đã học thử (nếu có), mở khóa phần tự luyện và cho phép chọn khóa học để gửi yêu cầu xếp lớp tới phân hệ Admin.
- Khi chuyển vai trò (Khách / Học viên / Giảng viên / Admin), cập nhật ngay Top Navbar và hiển thị khung xem trước/mô phỏng tương ứng để kiểm tra sự khớp vai trò.

Hãy xuất mã hoàn chỉnh, sạch sẽ, dễ chạy trực tiếp trên trình duyệt và có giải thích ngắn gọn cấu trúc file/code.
```