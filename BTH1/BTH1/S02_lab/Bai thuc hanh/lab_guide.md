# Hướng dẫn thực hành Session 02: Xây dựng trang web HTML đầu tiên

Môn IT-104 - Xây dựng ứng dụng web với HTML, CSS. Buổi thực hành 2 giờ: 90 phút lab (tài liệu này), 30 phút bài tổng hợp tại lớp (thư mục `Bai tong hop tren lop`).

## 1. Mục tiêu của buổi

Sau buổi này bạn tự làm được, không cần ai đọc cho chép:

- Khởi tạo một thư mục dự án có `index.html` và thư mục `images`.
- Dựng một trang hồ sơ cá nhân hoàn chỉnh bằng những thẻ đã học ở Session 01: bộ khung chuẩn, tiêu đề ba cấp, đoạn văn, ảnh có chữ thay thế, danh sách, liên kết mở ở tab mới, bảng có đầu bảng, thân bảng và ô gộp cột.
- Kiểm một trang bằng ba lớp: script kiểm cấu trúc, trình kiểm W3C, công cụ của trình duyệt.
- Soát một trang do AI sinh: tìm vấn đề bằng công cụ, sửa, và ghi lại quyết định giữ, sửa hay loại bỏ kèm bằng chứng.

## 2. Bối cảnh

Bạn Khúc An Nhiên, sinh viên năm nhất ngành Công nghệ thông tin, đang tìm nhóm làm bài tập lớn. Các nhóm trong lớp hẹn nhau: ai muốn vào nhóm thì gửi một trang hồ sơ, mở được trên điện thoại. An Nhiên đã viết sẵn nội dung vào tệp `noi_dung.txt` và vẽ một hình chân dung; phần dựng trang nhờ bạn. Người đọc hồ sơ là các bạn trưởng nhóm: họ cần thấy ngay An Nhiên biết làm gì, đã học ở đâu và liên hệ bằng cách nào.

Nhân vật, tên trường, tên lớp học trong buổi này đều là hư cấu.

### Trang bạn sẽ dựng

Làm xong chặng 5, trang `starter/index.html` mở ở chế độ thiết bị 390 px phải trông như ảnh dưới đây, kể cả tên trên tab. Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS. Chặng 8 (Nâng cao) mở rộng thêm, có ảnh riêng ở chặng đó.

![Trang hồ sơ hoàn chỉnh sau chặng 5 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất: tên của An Nhiên |
| 2 | Ảnh chân dung vuông, rộng 200 px |
| 3 | Một đoạn văn giới thiệu, chỉ một cụm in đậm |
| 4 | Mục lớn "Giới thiệu" và hai đoạn văn |
| 5 | Mục lớn "Kỹ năng", hai mục con, mỗi mục con một danh sách chấm tròn |
| 6 | Mục lớn "Dự án nhỏ", hai mục con, mỗi mục con một đoạn văn |
| 7 | Mục lớn "Học vấn" và bảng (chặng 5) |
| 8 | Mục lớn "Liên hệ", một câu và hai liên kết |

Cùng trang đó ở màn hình máy tính 1280 px:

![Trang hồ sơ hoàn chỉnh ở 1280 px](mau/mau_1280.png)

## 3. Chuẩn bị

| Thứ cần có | Ghi chú |
|---|---|
| VS Code | Mở cả thư mục `Bai thuc hanh` bằng lệnh Open Folder |
| Trình duyệt nhân Chromium (Chrome hoặc Edge) | Dùng F12, chế độ thiết bị, thẻ Elements như ở Session 01 |
| Python từ bản 3.10 | Để chạy `kiem_tra.py`; không cần cài thêm gì |
| Mạng | Cho trình kiểm W3C ở chặng 6 và chặng 7; mất mạng thì làm theo hướng dẫn của giảng viên |

Thư mục nhận từ giảng viên (giữ nguyên vị trí, không đổi tên):

```text
cong_cu/
  kiem_html.py            công cụ kiểm dùng chung, không sửa
Bai thuc hanh/
  lab_guide.md            tài liệu này
  kiem_tra.py             script kiểm của chặng 1 đến 5 và phần Nâng cao
  mau/                    ảnh giao diện mẫu của trang cần dựng
  starter/                thư mục dự án của bạn
    index.html            bộ khung tối thiểu, có chú thích việc cần làm
    noi_dung.txt          toàn bộ chữ của trang
    chan-dung.png         hình vẽ chân dung (ảnh gốc 400 x 400 px)
    ket_qua_kiem.md       phiếu ghi kết quả kiểm ở chặng 6
  phan_bien_ma_ai/        tài liệu của chặng 7
    trang-ai.html
    images/tram-sac.png   ảnh gốc 560 x 420 px
    nhat_ky.md
    kiem_tra.py
```

Phạm vi của buổi: chỉ dùng kiến thức Session 01. Không CSS (kể cả thuộc tính `style`), không JavaScript, không biểu mẫu, không thẻ bố cục ngữ nghĩa, không `caption`, `scope`, `colgroup`, không thẻ và thuộc tính trình bày đã lỗi thời (`font`, `center`, `border`, `align`), không dùng `table` để xếp bố cục. Trang hiện bằng kiểu mặc định của trình duyệt: chữ đen trên nền trắng, **bảng không có đường kẻ**. Bảng không có đường kẻ là đúng, không phải bạn làm sai; đường kẻ là việc của CSS ở Session 05.

Quy ước mã của môn vẫn như Session 01: thụt lề 2 khoảng trắng; tên thẻ và thuộc tính viết thường; giá trị thuộc tính trong ngoặc kép; thẻ không rỗng nào cũng có thẻ đóng; mỗi trang một `h1`, cấp tiêu đề không nhảy bậc; ảnh nào cũng có `alt`, `width`, `height`; tên tệp và thư mục viết thường, không dấu.

## 4. Các chặng và thời lượng

| Chặng | Việc | Tầng | Mức AI | Thời lượng | Tự kiểm bằng |
|---|---|---|---|---|---|
| 1 | Thư mục dự án và bộ khung chuẩn | Bắt buộc | AI-0 | 10 phút | `python kiem_tra.py 1` |
| 2 | Tiêu đề và đoạn văn | Bắt buộc | AI-0 | 15 phút | `python kiem_tra.py 2` |
| 3 | Ảnh chân dung và danh sách kỹ năng | Bắt buộc | AI-0 | 12 phút | `python kiem_tra.py 3` |
| 4 | Liên kết mở ở tab mới | Bắt buộc | AI-0 | 8 phút | `python kiem_tra.py 4` |
| 5 | Bảng học vấn | Bắt buộc | AI-0 | 15 phút | `python kiem_tra.py 5` |
| 6 | Kiểm bằng trình kiểm W3C và công cụ của trình duyệt | Bắt buộc | AI-0 | 10 phút | Phiếu `ket_qua_kiem.md` |
| 7 | Phản biện trang do AI sinh | Bắt buộc | AI-2 | 20 phút | Script, trình kiểm, trình duyệt, `nhat_ky.md` |
| | **Tổng tầng Bắt buộc** | | | **90 phút** | |
| 8 | Mở rộng trang hồ sơ | Nâng cao (tùy chọn) | AI-0 | Khoảng 30 phút, ngoài giờ | `python kiem_tra.py nang-cao` |

Hoàn thành tầng Bắt buộc và bài tổng hợp tại lớp là đạt buổi học. Chặng 8 không tính vào điều kiện đạt.

Chặng nào ứng với nội dung nào của Session 01:

| Chặng | Nội dung của buổi | Kiến thức đã học ở |
|---|---|---|
| 1 | Cấu trúc thư mục dự án, cấu trúc trang chuẩn | Lesson 02 |
| 2 | Tiêu đề `h1` đến `h3`, đoạn văn | Lesson 03 |
| 3 | Ảnh chân dung có `alt`, danh sách kỹ năng | Lesson 03 |
| 4 | Liên kết mở ở tab mới | Lesson 03 |
| 5 | Bảng có `thead`, `tbody`, `colspan` | Lesson 04 |
| 6 | Trình kiểm W3C, chế độ thiết bị, thẻ Elements | Lesson 01, 02, 04 |
| 7 | Soát một trang giới thiệu sản phẩm công nghệ | Cả bốn lesson |

Mức AI:

- **AI-0** (chặng 1 đến 6 và chặng 8): tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi. Được mở lại bài đọc Session 01.
- **AI-2** (chặng 7): được nhờ AI giải thích thông báo của công cụ và đề xuất cách sửa; mọi đề xuất phải tự kiểm chứng bằng công cụ và ghi vào nhật ký.

## 5. Cách dùng script kiểm

Mở cửa sổ dòng lệnh trong thư mục `Bai thuc hanh` (trong VS Code: Terminal, New Terminal), làm xong chặng nào thì gõ số chặng đó:

```text
python kiem_tra.py 3
```

Script đọc `starter/index.html` và kiểm **từ chặng 1 đến chặng bạn gõ**, nên lỡ làm hỏng phần của chặng trước bạn biết ngay. Mỗi mục in "Đạt" hoặc "Chưa đạt" kèm dòng trong tệp cần xem lại. Số mục tăng dần theo chặng; vài mục của nhóm "Quy tắc chung" chỉ xuất hiện khi trang đã có ảnh, liên kết hoặc bảng.

Khi chưa làm gì, lệnh `python kiem_tra.py 1` in ra như sau. Đây là điểm xuất phát, không phải lỗi của máy:

<!-- ket-qua: khoi-dau -->
```text
Kiểm bài Lab Session 02, chặng 1 - tệp: starter\index.html
Chặng 1 - Thư mục dự án và bộ khung chuẩn
  Chưa đạt  Thư mục images nằm cạnh index.html
              - Chưa thấy thư mục images/ tính từ thư mục chứa trang (starter/). Tạo thư mục images trong thư mục dự án.
  Chưa đạt  Ảnh chan-dung.png nằm trong thư mục images
              - Chưa thấy tệp images/chan-dung.png tính từ thư mục chứa trang (starter/). Chuyển tệp ảnh vào thư mục images.
  Chưa đạt  Không còn bản ảnh nằm ngoài thư mục images
              - Vẫn còn chan-dung.png trong thư mục starter/. Ảnh chỉ để một nơi: trong images.
  Đạt       Dòng khai báo loại tài liệu ở đầu tệp
  Chưa đạt  Phần tử gốc html có lang="vi"
              - Thẻ <html> chưa có thuộc tính lang="vi".
  Đạt       head và body nằm trong html, head đứng trước
  Chưa đạt  Khai báo bảng mã UTF-8 đứng đầu head
              - Chưa thấy <meta charset="UTF-8"> trong head.
  Chưa đạt  Thẻ viewport trong head
              - Chưa thấy thẻ viewport (<meta name="viewport" ...>) trong head.
  Chưa đạt  Tên trang (title) là "Hồ sơ của An Nhiên"
              - head cần đúng một thẻ title, đang có 0.
  Đạt       Nội dung hiển thị nằm trong body
Quy tắc chung (chặng nào cũng kiểm)
  Đạt       Thẻ mở nào cũng có thẻ đóng, đóng đúng thứ tự
  Đạt       Thẻ lồng nhau đúng quan hệ cha con
  Đạt       Không có CSS và JavaScript
  Đạt       Không có thẻ, thuộc tính trình bày lỗi thời
  Đạt       Chỉ dùng thẻ đã học ở buổi này
Kết quả: 8/15 mục đạt. Bài chưa đạt, sửa các mục trên rồi chạy lại.
Lệnh vừa chạy kiểm từ chặng 1 đến chặng 1. Còn 4 chặng có kiểm tự động (tới chặng 5).
```

Script không thay được hai việc: nó không biết trang trông thế nào trên màn hình, và nó không phải trình kiểm W3C. Hai việc đó làm ở chặng 6.

---

## Chặng 1. Thư mục dự án và bộ khung chuẩn

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 10 phút

**Mục tiêu.** Có một thư mục dự án đúng cấu trúc và một tệp `index.html` hợp lệ để các chặng sau đưa nội dung vào.

**Việc cần làm.**

1. Thư mục `starter` là thư mục dự án. Sắp xếp lại để nó có cấu trúc dưới đây; tệp ảnh chỉ nằm ở một nơi.

   ```text
   starter/
     index.html
     images/
       chan-dung.png
     noi_dung.txt
     ket_qua_kiem.md
   ```

2. Mở `starter/index.html`. Tệp mới có bộ khung tối thiểu. Hoàn thiện thẻ `html` và phần đầu trang theo quy ước của môn. Tên trang trên tab ghi ở đầu tệp `noi_dung.txt`.
3. Mở trang bằng trình duyệt để xem tên trang trên tab.

**Tự kiểm.** `python kiem_tra.py 1`

**Kết quả mong đợi.** Trang còn trắng, tab của trình duyệt hiện "Hồ sơ của An Nhiên". Script in:

<!-- ket-qua: 1 -->
```text
Kiểm bài Lab Session 02, chặng 1 - tệp: starter\index.html
Chặng 1 - Thư mục dự án và bộ khung chuẩn
  Đạt       Thư mục images nằm cạnh index.html
  Đạt       Ảnh chan-dung.png nằm trong thư mục images
  Đạt       Không còn bản ảnh nằm ngoài thư mục images
  Đạt       Dòng khai báo loại tài liệu ở đầu tệp
  Đạt       Phần tử gốc html có lang="vi"
  Đạt       head và body nằm trong html, head đứng trước
  Đạt       Khai báo bảng mã UTF-8 đứng đầu head
  Đạt       Thẻ viewport trong head
  Đạt       Tên trang (title) là "Hồ sơ của An Nhiên"
  Đạt       Nội dung hiển thị nằm trong body
Quy tắc chung (chặng nào cũng kiểm)
  Đạt       Thẻ mở nào cũng có thẻ đóng, đóng đúng thứ tự
  Đạt       Thẻ lồng nhau đúng quan hệ cha con
  Đạt       Không có CSS và JavaScript
  Đạt       Không có thẻ, thuộc tính trình bày lỗi thời
  Đạt       Chỉ dùng thẻ đã học ở buổi này
Kết quả: 15/15 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
Lệnh vừa chạy kiểm từ chặng 1 đến chặng 1. Còn 4 chặng có kiểm tự động (tới chặng 5).
```

**Lỗi thường gặp.**

- Chép ảnh vào `images` nhưng bản cũ vẫn nằm cạnh `index.html`: script báo còn bản ảnh nằm ngoài. Một tệp chỉ để một nơi, nếu không về sau không biết trang đang dùng bản nào.
- Trình soạn mã tự sinh sẵn bộ khung với `lang="en"` và tên trang "Document": đọc lại từng dòng trong phần đầu trang, đừng tin bản sinh sẵn.
- Dòng khai báo bảng mã không đứng đầu `head`: xem lại Lesson 02 mục 2.3.

---

## Chặng 2. Tiêu đề và đoạn văn

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 15 phút

**Mục tiêu.** Đưa toàn bộ phần chữ của hồ sơ vào trang sao cho đọc riêng các tiêu đề là ra dàn ý của trang.

**Việc cần làm.**

1. Đưa chữ trong `noi_dung.txt` vào phần thân trang, không đổi câu chữ. Ở chặng này chỉ làm tiêu đề và các câu văn; ba dòng kỹ năng của mỗi nhóm, bảng và hai liên kết để chặng sau.
2. Chọn cấp tiêu đề theo dàn ý sau, không theo cỡ chữ:

   ```text
   Khúc An Nhiên
     Giới thiệu
     Kỹ năng
       Kỹ năng chuyên môn
       Kỹ năng làm việc
     Dự án nhỏ
       Bản thiết kế ứng dụng nhắc lịch học
       Trang hồ sơ cá nhân
     Học vấn
     Liên hệ
   ```

3. Mục "Giới thiệu" có hai đoạn văn riêng. Mỗi dự án có một câu mô tả.
4. Trong câu ngay dưới tên, cụm "đang tìm nhóm làm bài tập lớn" là điều trưởng nhóm không được bỏ sót: đánh dấu đúng cụm đó là nội dung quan trọng, không đánh dấu cả câu.

**Tự kiểm.** `python kiem_tra.py 2`

**Kết quả mong đợi.** Trang hiện tên to nhất ở trên cùng, năm mục lớn, bốn mục con chữ nhỏ hơn mục lớn; cụm "đang tìm nhóm làm bài tập lớn" in đậm. Các mục "Kỹ năng chuyên môn", "Kỹ năng làm việc" và "Học vấn" mới có tiêu đề, chưa có nội dung. Script in thêm nhóm:

<!-- ket-qua: 2 -->
```text
Kiểm bài Lab Session 02, chặng 1 đến 2 - tệp: starter\index.html
Chặng 2 - Tiêu đề và đoạn văn
  Đạt       Đúng một h1, cấp tiêu đề không nhảy bậc
  Đạt       Dàn ý của trang khớp với đề
  Đạt       Câu giới thiệu dưới tên nằm trong một đoạn văn
  Đạt       Cụm "đang tìm nhóm làm bài tập lớn" được đánh dấu là nội dung quan trọng (chỉ cụm đó)
  Đạt       Mục Giới thiệu: đoạn thứ nhất là một đoạn văn
  Đạt       Mục Giới thiệu: đoạn thứ hai là một đoạn văn
  Đạt       Mục Giới thiệu có hai đoạn văn riêng
  Đạt       Mô tả dự án thứ nhất là một đoạn văn
  Đạt       Mô tả dự án thứ hai là một đoạn văn
  Đạt       Câu mở đầu mục Liên hệ là một đoạn văn
(...các nhóm khác: mọi mục đạt...)
Kết quả: 25/25 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
Lệnh vừa chạy kiểm từ chặng 1 đến chặng 2. Còn 3 chặng có kiểm tự động (tới chặng 5).
```

![Kết quả sau chặng 2 ở 390 px](mau/chang_2_390.png)

**Lỗi thường gặp.**

- Chọn `h4` cho mục con vì muốn chữ nhỏ hơn: script báo nhảy cấp. Cỡ chữ là việc của CSS; cấp tiêu đề nói mục nào nằm trong mục nào.
- Câu văn gõ thẳng vào `body`, không có thẻ nào bao: trình duyệt vẫn hiện chữ, nhưng script báo chữ đang nằm trực tiếp trong `body`.
- Quên một thẻ đóng của tiêu đề: mọi thứ phía sau to và đậm bất thường. Xem lại Lesson 02 mục 3.2.

---

## Chặng 3. Ảnh chân dung và danh sách kỹ năng

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 12 phút

**Mục tiêu.** Trang có ảnh chân dung hiện đúng kích thước, có chữ thay thế; hai nhóm kỹ năng thành hai danh sách.

**Việc cần làm.**

1. Đặt ảnh `chan-dung.png` ngay dưới tên. Ảnh gốc 400 x 400 px, trên trang hiện rộng 200 px và không méo.
2. Viết chữ thay thế mô tả những gì có trong hình (một câu ngắn). Khi ảnh không tải được, trình duyệt hiện chữ thay thế ở chỗ của ảnh, nên người xem vẫn biết ở đó có gì. Không ghi tên tệp, không ghi chung chung kiểu "hình ảnh".
3. Dưới mỗi tiêu đề nhóm kỹ năng, đưa ba kỹ năng của nhóm đó vào trang. Ba kỹ năng ngang hàng nhau, không có thứ tự trước sau.

**Tự kiểm.** `python kiem_tra.py 3`

**Kết quả mong đợi.** Ảnh hiện dưới tên, vuông, rộng 200 px. Mỗi nhóm kỹ năng là ba dòng có chấm tròn đầu dòng. Script in thêm nhóm:

<!-- ket-qua: 3 -->
```text
Kiểm bài Lab Session 02, chặng 1 đến 3 - tệp: starter\index.html
Chặng 3 - Ảnh chân dung và danh sách kỹ năng
  Đạt       Ảnh chân dung: đường dẫn tới tệp ảnh
  Đạt       Ảnh chân dung: chữ thay thế (alt) mô tả ảnh
  Đạt       Ảnh chân dung: kích thước hiển thị đúng tỷ lệ
  Đạt       Ba kỹ năng chuyên môn là một danh sách không thứ tự
  Đạt       Ba kỹ năng làm việc là một danh sách không thứ tự
  Đạt       Danh sách kỹ năng chuyên môn nằm dưới tiêu đề của nó
  Đạt       Danh sách kỹ năng làm việc nằm dưới tiêu đề của nó
(...các nhóm khác: mọi mục đạt...)
Kết quả: 33/33 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
Lệnh vừa chạy kiểm từ chặng 1 đến chặng 3. Còn 2 chặng có kiểm tự động (tới chặng 5).
```

![Kết quả sau chặng 3 ở 390 px](mau/chang_3_390.png)

Thử một lần: đổi tạm tên thư mục `images` thành tên khác rồi tải lại trang. Trình duyệt hiện biểu tượng ảnh hỏng kèm chữ thay thế bạn đã viết. Đổi tên thư mục lại như cũ trước khi làm tiếp.

**Lỗi thường gặp.**

- Ảnh không hiện: đường dẫn trong `src` tính từ thư mục chứa `index.html`; soát từng chữ, kể cả chữ `s` trong `images`.
- Ảnh bị kéo dài: bề rộng và chiều cao phải cùng tỷ lệ với ảnh gốc.
- Sáu kỹ năng dồn vào một danh sách: script báo danh sách có 6 mục, đề có 3. Mỗi nhóm một danh sách, nằm dưới tiêu đề của nhóm.

---

## Chặng 4. Liên kết mở ở tab mới

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 8 phút

**Mục tiêu.** Mục "Liên hệ" có hai liên kết bấm được; bấm xong trang hồ sơ vẫn còn nguyên ở tab cũ.

**Việc cần làm.** Thêm hai liên kết vào mục "Liên hệ", sau câu mở đầu của mục. Cả hai mở trang đích ở tab mới, viết đủ như quy ước của Lesson 03 cho liên kết mở tab mới.

| Chữ bấm | Địa chỉ đích |
|---|---|
| Trang cá nhân trên mạng của An Nhiên | `https://example.com/an-nhien` |
| Thư mục bài tập đã nộp | `https://example.com/an-nhien/bai-tap` |

`example.com` là tên miền dành cho ví dụ, không phải trang thật của ai; bấm vào chỉ để xem liên kết mở ở đâu.

**Tự kiểm.** `python kiem_tra.py 4`

**Kết quả mong đợi.** Hai dòng chữ màu xanh có gạch chân ở cuối trang. Bấm vào từng dòng: một tab mới mở ra, tab cũ vẫn là trang hồ sơ. Script in thêm nhóm:

<!-- ket-qua: 4 -->
```text
Kiểm bài Lab Session 02, chặng 1 đến 4 - tệp: starter\index.html
Chặng 4 - Liên kết mở ở tab mới
  Đạt       Liên kết tới trang cá nhân trên mạng: đúng địa chỉ, mở ở tab mới
  Đạt       Liên kết tới thư mục bài tập: đúng địa chỉ, mở ở tab mới
  Đạt       Hai liên kết nằm trong mục Liên hệ
(...các nhóm khác: mọi mục đạt...)
Kết quả: 37/37 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
Lệnh vừa chạy kiểm từ chặng 1 đến chặng 4. Còn 1 chặng có kiểm tự động (tới chặng 5).
```

![Kết quả sau chặng 4 ở 390 px](mau/chang_4_390.png)

**Lỗi thường gặp.**

- Lấy địa chỉ làm chữ bấm: người đọc không biết bấm vào thì tới đâu. Chữ bấm nói điều người đọc sẽ thấy ở trang đích.
- Chữ không xanh, không gạch chân, bấm không có gì xảy ra: thẻ liên kết chưa có địa chỉ đích.
- Mở tab mới nhưng thiếu phần đi kèm: script báo thiếu thuộc tính nào; xem lại Lesson 03 mục 2.3.

---

## Chặng 5. Bảng học vấn

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 15 phút

**Mục tiêu.** Mục "Học vấn" có một bảng dữ liệu chia đầu bảng và thân bảng, có một ô gộp cột, mọi hàng chiếm đúng 4 cột.

**Việc cần làm.** Dựng bảng dưới đây trong mục "Học vấn", chữ trong các ô chép đúng như đề.

| Giai đoạn | Nơi học | Xếp loại | Điểm trung bình |
|---|---|---|---|
| 2023 đến 2026 | Trường trung học phổ thông Đồi Sim | Giỏi | 8,6 |
| Hè 2026 | Lớp tin học cơ bản ở nhà văn hóa phường | Đạt | 9,0 |
| 2026 đến nay | Ngành Công nghệ thông tin, năm thứ nhất | Chưa có kết quả học kỳ I (một ô rộng hai cột) | |

- Hàng tên cột và ba hàng dữ liệu thuộc hai phần khác nhau của bảng.
- Hàng cuối chưa có xếp loại và điểm: hai chỗ đó là **một ô** trải sang phải hai cột.
- Trước khi viết mã, đếm cho từng hàng: số ô viết trong hàng và số cột hàng đó chiếm. Ví dụ hàng "Hè 2026": 4 ô, chiếm 4 cột.

**Tự kiểm.** `python kiem_tra.py 5`, hoặc `python kiem_tra.py` (không ghi số thì kiểm cả năm chặng).

**Kết quả mong đợi.** Bảng hiện dưới tiêu đề "Học vấn", **không có đường kẻ**; hàng tên cột in đậm và căn giữa; ô "Chưa có kết quả học kỳ I" nằm dưới hai cột "Xếp loại" và "Điểm trung bình". Script in thêm nhóm:

<!-- ket-qua: 5 -->
```text
Kiểm bài Lab Session 02, chặng 1 đến 5 - tệp: starter\index.html
Chặng 5 - Bảng học vấn
  Đạt       Bảng học vấn: các phần của bảng (đầu, thân, chân)
  Đạt       Bảng học vấn: mọi hàng chiếm đúng 4 cột
  Đạt       Bảng học vấn: nội dung và loại ô đúng vị trí
  Đạt       Bảng nằm trong mục Học vấn
(...các nhóm khác: mọi mục đạt...)
Kết quả: 43/43 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
```

Trang hoàn chỉnh sau chặng này là ảnh ở mục "Trang bạn sẽ dựng". Sơ đồ ô của bảng (viền và nền vàng chỉ để nhìn ô; bài của bạn không có viền):

![Sơ đồ ô của bảng học vấn ở chặng 5](mau/so_do_o.png)

**Lỗi thường gặp.**

- Gộp cột rồi vẫn viết thêm một ô trong hàng: hàng đó chiếm 5 cột, bảng thừa một cột không có tên. Đếm lại theo quy tắc ở Lesson 04 mục 2.3.
- Hàng tên cột viết bằng ô dữ liệu: chữ không đậm, và script báo ô gọi tên cột cần là ô tiêu đề.
- Thêm `border="1"` để thấy đường kẻ: đó là thuộc tính trình bày đã lỗi thời. Muốn nhìn rõ các ô trong lúc làm, dùng thẻ Elements và rê chuột lên từng ô.

---

## Chặng 6. Kiểm bằng trình kiểm W3C và công cụ của trình duyệt

- Tầng: Bắt buộc
- Mức AI: AI-0
- Thời lượng: 10 phút

**Mục tiêu.** Xác nhận trang hồ sơ đạt cả ba lớp kiểm và ghi lại kết quả thật vào phiếu `starter/ket_qua_kiem.md`.

**Việc cần làm.**

1. Lớp 1, script: chạy `python kiem_tra.py`. Ghi số mục đạt vào phiếu.
2. Lớp 2, trình kiểm W3C (bắt buộc khi có mạng): mở `https://validator.w3.org/nu/`, chọn cách kiểm "file upload", gửi `index.html`. Trang đạt khi **không lỗi và không cảnh báo**. Ghi số lỗi, số cảnh báo vào phiếu.
3. Thử phá có chủ đích: xóa tạm thuộc tính gộp cột ở hàng cuối của bảng, lưu, gửi lại cho trình kiểm. Ghi vào phiếu trình kiểm xếp vấn đề này vào loại lỗi hay loại cảnh báo. Trả thuộc tính về như cũ và gửi kiểm lại lần cuối.
4. Lớp 3, trình duyệt: mở trang, nhấn F12, bật chế độ thiết bị, chọn bề rộng 390 px. Trang phải đọc được, chữ không bị thu nhỏ, ảnh hiện, không phải cuộn ngang. Đổi sang bề rộng 1280 px và xem lại.
5. Ở thẻ Elements, rê chuột lên phần tử ảnh và phần tử bảng, đọc kích thước trình duyệt báo. Ghi vào phiếu: kích thước hiển thị của ảnh, bề rộng của bảng ở 390 px.

**Kết quả mong đợi** (lời giải mẫu, đo ngày 12/11/2026 bằng trình duyệt nhân Chromium bản 157 và trình kiểm Nu Html Checker):

| Việc kiểm | Kết quả của trang đạt |
|---|---|
| `python kiem_tra.py` | Mọi mục đạt |
| Trình kiểm W3C | 0 lỗi, 0 cảnh báo |
| Trình kiểm W3C sau khi xóa tạm thuộc tính gộp cột | 0 lỗi, 1 cảnh báo về số cột của hàng cuối |
| Chế độ thiết bị 390 px | Không cuộn ngang; ảnh hiện 200 x 200 px (ảnh gốc 400 x 400 px); bảng rộng 374 px |
| Bề rộng 1280 px | Không cuộn ngang; bảng rộng 553 px |

Bề rộng bảng của bạn có thể lệch vài px nếu máy dùng phông chữ khác. Điều rút ra từ bước 3: bảng lệch số cột chỉ là cảnh báo, nên một trang "không lỗi" chưa chắc đã xong; tiêu chí của môn là không lỗi và không cảnh báo.

**Lỗi thường gặp.**

- Kéo hẹp cửa sổ trình duyệt thay cho chế độ thiết bị: hai cách cho kết quả khác nhau với trang có vấn đề về bề rộng. Luôn dùng chế độ thiết bị.
- Sửa thử ngay trên thẻ Elements rồi tưởng tệp đã đổi: thẻ Elements chỉ sửa cây phần tử đang hiện, tệp `index.html` không đổi (Lesson 01 mục 4.2).
- Phòng máy mất mạng: ghi "chưa kiểm được" ở dòng trình kiểm của phiếu, làm tiếp bước 4 và 5; giảng viên sẽ thông báo cách kiểm bù.

---

## Chặng 7. Phản biện trang do AI sinh

- Tầng: Bắt buộc
- Mức AI: AI-2 (được nhờ AI giải thích thông báo của công cụ và đề xuất cách sửa; mọi đề xuất phải tự kiểm chứng và ghi vào nhật ký)
- Thời lượng: 20 phút

**Bối cảnh.** Nhóm của bạn Bảo cùng lớp làm sản phẩm mẫu "Trạm sạc để bàn Tổ Ong H6" cho buổi trưng bày ý tưởng của khoa. Bảo nhờ một trợ lý AI viết trang giới thiệu, mở trên máy tính thấy ổn nên định in mã QR dẫn tới trang. Khách tới gian trưng bày sẽ quét mã bằng điện thoại, và ban tổ chức chỉ nhận trang nào qua trình kiểm không lỗi, không cảnh báo. Bảo nhờ bạn soát trước khi nộp.

**Yêu cầu.** Trang `phan_bien_ma_ai/trang-ai.html` có một số vấn đề thuộc phạm vi Session 01; đề không nói bao nhiêu và ở đâu. Phần lớn trang là đúng.

1. Dùng đủ ba nguồn bằng chứng: script (trong thư mục `phan_bien_ma_ai`, chạy `python kiem_tra.py`), trình kiểm W3C, công cụ của trình duyệt (chế độ thiết bị 390 px và thẻ Elements). Mỗi công cụ thấy một phần khác nhau; có vấn đề chỉ một công cụ thấy.
2. Với mỗi vấn đề: chỉ ra dòng trong tệp, nêu hậu quả với người xem trang, sửa ngay trong `trang-ai.html`.
3. Ghi nhật ký giữ - sửa - loại bỏ vào `phan_bien_ma_ai/nhat_ky.md`: ít nhất 5 dòng, trong đó ít nhất 2 dòng "Giữ" cho đoạn bạn đã soát và thấy đúng. Cột bằng chứng ghi điều công cụ báo hoặc số đo bạn đọc được, không ghi "em thấy".
4. Nếu có nhờ AI: ghi ở cuối nhật ký bạn đã hỏi gì, đề xuất nào giữ, đề xuất nào loại và vì sao.

**Đầu vào.** `trang-ai.html`, `images/tram-sac.png` (ảnh gốc 560 x 420 px), `nhat_ky.md` (có sẵn mẫu bảng và một dòng ví dụ).

**Đầu ra.** `trang-ai.html` đã sửa và `nhat_ky.md` đã điền. Mẫu bảng nhật ký, dòng đầu là ví dụ:

| Đoạn mã (dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `<html lang="vi">` (dòng 2) | Giữ | Nội dung tiếng Việt, khai báo đúng ngôn ngữ | Script: mục "Phần tử gốc html có lang" đạt; trình kiểm không báo gì về dòng 2 |
| ... | Giữ, Sửa hoặc Loại bỏ | ... | Thông báo của công cụ, số đo, điều thấy ở thẻ Elements |

**Kết quả mong đợi sau khi sửa.** Trình kiểm W3C: 0 lỗi, 0 cảnh báo. Ở chế độ thiết bị 390 px: chữ không bị thu nhỏ, phần chữ rộng hết bề ngang màn hình, không phải cuộn ngang, ảnh sản phẩm vẫn còn và không méo. Nội dung của trang không mất câu nào. Script in:

<!-- ket-qua: phan-bien-sau -->
```text
Kiểm bài Lab Session 02, chặng 7 (trang do AI sinh) - tệp: trang-ai.html
  Đạt       Dòng khai báo loại tài liệu ở đầu tệp
  Đạt       Phần tử gốc html có lang="vi"
  Đạt       head và body nằm trong html, head đứng trước
  Đạt       Khai báo bảng mã UTF-8 đứng đầu head
  Đạt       Thẻ viewport trong head
  Đạt       Tên trang (title) không rỗng
  Đạt       Nội dung hiển thị nằm trong body
  Đạt       Thẻ mở nào cũng có thẻ đóng, đóng đúng thứ tự
  Đạt       Thẻ lồng nhau đúng quan hệ cha con
  Đạt       Không có CSS và JavaScript
  Đạt       Không có thẻ, thuộc tính trình bày lỗi thời
  Đạt       Chỉ dùng thẻ đã học ở buổi này
  Đạt       Bảng chỉ dùng cho dữ liệu, có ô tiêu đề
  Đạt       Đúng một h1, cấp tiêu đề không nhảy bậc
  Đạt       Ảnh nào cũng có src đúng, alt, width, height
  Đạt       Liên kết nào cũng có href, chữ bấm; mở tab mới thì kèm rel="noopener"
  Đạt       Bảng nào cũng có số cột nhất quán, ô trong đầu bảng là th
Kết quả: 17/17 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
```

Script đạt hết chưa có nghĩa là trang đã ổn: nó chỉ kiểm quy tắc chung, không nhìn thấy màn hình.

**Lỗi thường gặp.**

- Chỉ sửa điều trình kiểm báo rồi dừng: trình kiểm không biết trang trông thế nào trên điện thoại và không biết dàn ý của trang có hợp lý không.
- Nhờ AI viết lại cả trang rồi nộp: nhật ký không có bằng chứng, và bản viết lại có thể làm mất phần đang đúng. Mỗi thay đổi phải có một dòng nhật ký.
- Sửa cả những đoạn vốn đúng: trước khi sửa, hỏi công cụ nào cho thấy đoạn đó sai.
- Sửa đúng một chỗ công cụ chỉ ra rồi dừng: công cụ có thể chỉ nêu chỗ đầu tiên của một kiểu vấn đề; những chỗ cùng kiểu ở dòng khác bạn phải tự soát.

---

## Chặng 8. Mở rộng trang hồ sơ

- Tầng: Nâng cao (tùy chọn), làm ngoài giờ
- Mức AI: AI-0
- Thời lượng: khoảng 30 phút

**Mục tiêu.** Bảng học vấn có thêm ô gộp hàng và chân bảng; trang có thêm một trích dẫn và dòng ghi chú cuối trang.

**Việc cần làm.** Làm tiếp ngay trên trang hồ sơ đã qua chặng 5.

1. Bảng học vấn thành bảng dưới đây. Hai giai đoạn đầu cùng xếp loại: chữ "Giỏi" chỉ viết một lần, trong một ô cao hai hàng. Câu ghi chú nằm trong chân bảng, trong một ô rộng hết bề ngang bảng.

   | Giai đoạn | Nơi học | Xếp loại | Điểm trung bình |
   |---|---|---|---|
   | 2019 đến 2023 | Trường trung học cơ sở Cầu Mây | Giỏi | 8,9 |
   | 2023 đến 2026 | Trường trung học phổ thông Đồi Sim | (chung ô với hàng trên) | 8,6 |
   | Hè 2026 | Lớp tin học cơ bản ở nhà văn hóa phường | Đạt | 9,0 |
   | 2026 đến nay | Ngành Công nghệ thông tin, năm thứ nhất | Chưa có kết quả học kỳ I (một ô rộng hai cột) | |
   | Điểm trung bình tính theo thang 10. (một ô rộng cả 4 cột) | | | |

2. Thêm mục lớn "Lời thầy dặn" đứng trước mục "Liên hệ", nội dung ở cuối `noi_dung.txt`: một câu dẫn, rồi câu của thầy là lời chép nguyên văn từ nơi khác.
3. Cuối trang, sau mục "Liên hệ": một đường kẻ ngang rồi dòng "Cập nhật lần cuối: tháng 11 năm 2026."

**Tự kiểm.** `python kiem_tra.py nang-cao` (kiểm cả năm chặng với bảng mới), rồi trình kiểm W3C và chế độ thiết bị 390 px như chặng 6. Sau khi làm chặng 8, lệnh `python kiem_tra.py 5` sẽ báo bảng khác đề của chặng 5; đó là điều bình thường, từ đây dùng lệnh có `nang-cao`.

**Kết quả mong đợi.** Ví dụ đếm cột cho hàng "2023 đến 2026": 3 ô viết trong hàng cộng 1 cột do ô "Giỏi" trải xuống là 4 cột. Trình kiểm W3C: 0 lỗi, 0 cảnh báo; bảng rộng 374 px ở 390 px. Script in:

<!-- ket-qua: nang-cao -->
```text
Kiểm bài Lab Session 02, chặng 1 đến 5 và phần Nâng cao - tệp: starter\index.html
Chặng 5 và phần Nâng cao - Bảng học vấn mở rộng, trích dẫn, ghi chú cuối trang
  Đạt       Bảng học vấn mở rộng: các phần của bảng (đầu, thân, chân)
  Đạt       Bảng học vấn mở rộng: mọi hàng chiếm đúng 4 cột
  Đạt       Bảng học vấn mở rộng: nội dung và loại ô đúng vị trí
  Đạt       Bảng nằm trong mục Học vấn
  Đạt       Lời thầy dặn được đánh dấu là trích dẫn
  Đạt       Trích dẫn nằm trong mục Lời thầy dặn
  Đạt       Có đường kẻ ngang tách phần ghi chú cuối trang
  Đạt       Dòng ghi chú cuối trang là một đoạn văn
  Đạt       Dòng ghi chú đứng cuối trang, sau mục Liên hệ
(...các nhóm khác: mọi mục đạt...)
Kết quả: 48/48 mục đạt. Phần cấu trúc đã đạt.
Còn hai việc script không làm thay bạn:
  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.
  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.
```

![Trang hồ sơ sau chặng 8 ở 390 px](mau/nang_cao_390.png)

Sơ đồ ô của bảng sau khi mở rộng (viền và nền vàng chỉ để nhìn ô):

![Sơ đồ ô của bảng học vấn mở rộng](mau/so_do_o_nang_cao.png)

---

## 6. Tổng kết buổi (5 phút cuối của phần lab)

Trả lời miệng với bạn bên cạnh, mỗi câu một ý:

1. Trong ba lớp kiểm, lớp nào thấy được điều mà hai lớp kia không thấy? Nêu một ví dụ bạn gặp trong buổi.
2. Vì sao "không lỗi" trên trình kiểm chưa đủ để coi là xong?
3. Ở chặng 7, đoạn nào bạn quyết định giữ và bằng chứng là gì?

## 7. Nộp bài

Nén thành một tệp `.zip` đặt tên `[Tên lớp]_IT104_Session02_Lab` (ví dụ `CNTT1_IT104_Session02_Lab.zip`), bên trong có:

- thư mục `starter` (gồm `index.html`, `images/chan-dung.png`, `ket_qua_kiem.md`);
- thư mục `phan_bien_ma_ai` (gồm `trang-ai.html` đã sửa, `images/tram-sac.png`, `nhat_ky.md`).

Nộp theo kênh giảng viên thông báo.

## 8. Thang điểm của lab (10 điểm)

| Phần | Tiêu chí | Điểm |
|---|---|---|
| Trang hồ sơ (chặng 1 đến 6) | Script: tỷ lệ mục đạt của `python kiem_tra.py` | 3,6 |
| | Trình kiểm W3C: không lỗi, không cảnh báo | 1,2 |
| | Hiển thị ở 390 px và 1280 px: đọc được, ảnh hiện, không cuộn ngang | 0,6 |
| | Chất lượng mã script không kiểm được: thụt lề, chữ thay thế đúng nội dung ảnh, phiếu `ket_qua_kiem.md` ghi số liệu thật | 0,6 |
| Phản biện (chặng 7) | Tìm ra vấn đề, chỉ đúng dòng | 1,2 |
| | Bằng chứng từ công cụ cho từng vấn đề | 0,8 |
| | Tệp đã sửa đạt cả ba lớp kiểm | 1,0 |
| | Nhật ký giữ - sửa - loại bỏ đủ dòng, có dòng "Giữ" hợp lý | 0,8 |
| | Ghi trung thực việc dùng AI | 0,2 |

## 9. Tự học thêm

Những điều bạn có thể thắc mắc trong buổi nhưng thuộc buổi sau: kẻ đường viền và tô màu cho bảng, đổi cỡ chữ, xếp ảnh nằm cạnh chữ (CSS, từ Session 05); chia trang thành phần đầu, phần chính, phần chân bằng thẻ riêng và làm biểu mẫu liên hệ (Session 03).

## Phụ lục. Tệp theo từng chặng

| Chặng | Tệp bạn sửa hoặc tạo | Tệp chỉ đọc |
|---|---|---|
| 1 | `starter/index.html`, thư mục `starter/images` | `starter/noi_dung.txt` |
| 2, 3, 4, 5 | `starter/index.html` | `starter/noi_dung.txt`, tài liệu này |
| 6 | `starter/ket_qua_kiem.md` | `starter/index.html` |
| 7 | `phan_bien_ma_ai/trang-ai.html`, `phan_bien_ma_ai/nhat_ky.md` | `phan_bien_ma_ai/images/tram-sac.png` |
| 8 | `starter/index.html` | `starter/noi_dung.txt` |
