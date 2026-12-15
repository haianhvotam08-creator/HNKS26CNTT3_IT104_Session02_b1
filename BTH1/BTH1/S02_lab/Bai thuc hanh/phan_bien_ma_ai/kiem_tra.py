"""Chặng 7 - kiểm các quy tắc chung của môn trên trang do AI sinh.
    python kiem_tra.py              kiểm trang-ai.html nằm cạnh tệp này
    python kiem_tra.py duong/dan/trang-ai.html

Script này chỉ kiểm quy tắc chung áp dụng cho mọi trang của môn; nó không biết trang
trông thế nào trên màn hình. Kết quả của script là một trong ba nguồn bằng chứng của bài,
cùng với trình kiểm W3C và công cụ của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bai thuc hanh.")

k = BaiKiem(__file__, "Lab Session 02, chặng 7 (trang do AI sinh)", mac_dinh="trang-ai.html")
k.bo_khung()
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y()
k.moi_anh_va_lien_ket()
k.moi_bang()
k.ket_luan()
