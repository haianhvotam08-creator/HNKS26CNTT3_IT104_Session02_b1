# Nhật ký giữ - sửa - loại bỏ: trang Trạm sạc để bàn Tổ Ong H6

Họ tên:Dương Hoàng Anh
Lớp: HN-KS26-CNTT3

Mỗi dòng là một đoạn mã bạn đã soát. Ít nhất 5 dòng, trong đó ít nhất 2 dòng "Giữ".
Cột bằng chứng ghi điều công cụ báo hoặc số đo bạn đọc được: tên mục của script, thông báo của trình kiểm, bề rộng ở chế độ thiết bị, điều thấy ở thẻ Elements.

| Đoạn mã (dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `<html lang="vi">` (dòng 2) | Giữ | Nội dung tiếng Việt, khai báo đúng ngôn ngữ | Script: mục "Phần tử gốc html có lang" đạt; trình kiểm không báo gì về dòng 2 |
| `<meta name="viewport" content="width=device-width, initial-scale=1.0">` (dòng 5) | Giữ | Giúp trang hiển thị đúng tỷ lệ trên màn hình điện thoại 390 px, không bị thu nhỏ chữ | Script: mục "Thẻ viewport trong head" đạt |
| `<img ... width="560" height="420">` (dòng 10) | Sửa | Bề rộng 560 px lớn hơn màn hình 390 px gây cuộn ngang; sửa thành `width="320" height="240"` để giữ nguyên tỷ lệ 4:3 của ảnh gốc (560 x 420) mà vừa khung 390 px | Script: mục ảnh vẫn đạt tỷ lệ; trên khung 390 px bề rộng 320 px nhỏ hơn vùng nội dung (~374 px) nên không gây cuộn ngang |
| `<p>Mở hộp, bạn sẽ thấy: <ul>...</ul></p>` (dòng 19–25) | Sửa | Danh sách `<ul>` không được đặt bên trong đoạn văn `<p>`; đóng `</p>` ngay sau câu dẫn ở dòng 19 và bỏ thẻ `</p>` thừa ở dòng 25 | Script trước khi sửa báo Chưa đạt ở mục "Thẻ lồng nhau đúng quan hệ cha con" (`<ul>` ở dòng 20 nằm trong `<p>` ở dòng 19); sau khi sửa mục này Đạt |
| `<h4>Cổng sạc</h4>` (dòng 27) và `<h4>Kích thước và khối lượng</h4>` (dòng 58) | Sửa | Đứng ngay sau `<h2>Thông số kỹ thuật</h2>` nên bị nhảy cấp tiêu đề; sửa cả hai thành `<h3>` | Script trước khi sửa báo Chưa đạt ở mục "Đúng một h1, cấp tiêu đề không nhảy bậc" (dòng 27); tự soát thêm dòng 58 cùng lỗi và sửa cả hai, sau khi sửa mục này Đạt |
| `<table>` có `<thead>`, `<tbody>`, `<tfoot>`, `colspan="2"`, `colspan="3"` (dòng 28–57) | Giữ | Bảng dữ liệu có đủ đầu bảng, thân bảng, chân bảng và số cột mỗi hàng đều bằng 3 | Script: mục "Bảng chỉ dùng cho dữ liệu, có ô tiêu đề" và "Bảng nào cũng có số cột nhất quán" đều Đạt |
| `<a href="https://example.com/to-ong-h6/dat-mua" target="_blank" rel="noopener">` (dòng 68) | Giữ | Liên kết mở tab mới có đủ `href`, chữ bấm rõ nghĩa và `rel="noopener"` | Script: mục "Liên kết nào cũng có href, chữ bấm; mở tab mới thì kèm rel=\"noopener\"" Đạt |

## Công cụ nào thấy vấn đề nào

| Vấn đề | Script | Trình kiểm W3C | Chế độ thiết bị 390 px | Thẻ Elements |
|---|---|---|---|---|
| `<ul>` nằm trong `<p>` (dòng 19–25) | Thấy (báo lỗi lồng thẻ dòng 19–20) | Thấy (báo lỗi thẻ đóng `</p>` thừa) | Không thấy | Thấy trình duyệt tự đóng `<p>` trước `<ul>` |
| Nhảy cấp `<h4>` sau `<h2>` (dòng 27, 58) | Thấy (báo dòng 27; dòng 58 tự soát thêm) | Không thấy | Không thấy | Thấy thẻ `<h4>` dưới `<h2>` |
| Ảnh `width="560"` quá rộng ở 390 px (dòng 10) | Không thấy (vì vẫn đúng tỷ lệ 4:3) | Không thấy | Thấy (gây cuộn ngang) | Thấy kích thước ảnh 560 x 420 px vượt quá 390 px |

## Việc dùng AI (bỏ trống nếu không dùng)

- Tôi đã hỏi: Nhờ AI kiểm tra tiến độ hoàn thành bài lab và rà soát, sửa các lỗi còn sót trong `trang-ai.html`.
- Đề xuất tôi giữ, và cách tôi kiểm chứng: Sửa lỗi lồng `<ul>` trong `<p>`, sửa `<h4>` thành `<h3>` ở dòng 27 và 58, giảm kích thước hiển thị ảnh từ 560 x 420 xuống 320 x 240 (giữ tỷ lệ 4:3); kiểm chứng bằng `python kiem_tra.py` đạt 17/17 mục.
- Đề xuất tôi loại, và vì sao: Không có (tự kiểm tra thêm trên trình kiểm W3C và chế độ thiết bị 390 px của trình duyệt trước khi nộp).
