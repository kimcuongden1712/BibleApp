"""Replace inventoried legacy document paths by explicit canonical pointers.

Original bytes must already be preserved by prepare_history.py. No assets, data,
application source or dependencies are modified. Python standard library only.
"""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
HISTORY=ROOT/'docs/history/pre-baseline-1.0'
manifest=json.loads((HISTORY/'manifest.json').read_text('utf-8'))['files']
MAPPING={
 '01-yeu-cau-san-pham.md':('Yêu cầu sản phẩm','01-product/product-specification.md'),
 '02-khao-sat-va-quyet-dinh.md':('Nghiên cứu và quyết định','01-product/research-and-decisions.md'),
 '03-product-backlog.md':('Backlog và tiêu chí nghiệm thu','02-requirements/backlog.md'),
 '04-chuyen-doi-pdf-mot-lan.md':('Chuẩn bị dữ liệu nội dung','04-architecture/content-preparation.md'),
 '05-ten-ung-dung-va-aso.md':('Tên, định hướng và metadata','01-product/research-and-decisions.md'),
 '06-nen-tang-va-lo-trinh.md':('Android và lộ trình','05-delivery/platform-and-roadmap.md'),
 '07-thiet-ke-ux-va-handoff.md':('Đặc tả UX/UI','03-ux-ui/ux-specification.md'),
 '08-danh-gia-ux-va-do-phu-requirements.md':('Đánh giá UX và kiểm thử','03-ux-ui/ux-specification.md'),
 '09-cap-nhat-thiet-ke-sau-ux-review.md':('Lịch sử thay đổi thiết kế','07-feedback/feedback-and-changes.md'),
 '10-cai-dat-gop-y-va-cau-kinh.md':('Góp ý và footer','03-ux-ui/ux-specification.md'),
}
for name,(title,target) in MAPPING.items():
    path=ROOT/'docs'/name
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if digest!=manifest['docs/'+name]['sha256']:
        if '<!-- CANONICAL-REDIRECT NL-REQ-1.0 -->' in path.read_text('utf-8'):
            continue
        raise SystemExit('Legacy file changed after snapshot;review before replacing: '+name)
    if not (ROOT/'docs'/target).is_file():
        raise SystemExit('Canonical target missing: '+target)
    text=(f'# {title} — đường dẫn cũ\n\n'
          '<!-- CANONICAL-REDIRECT NL-REQ-1.0 -->\n\n'
          'Nội dung đã được hợp nhất vào bộ đặc tả **NL-REQ-1.0** ngày 25/10/2026. '
          'Trang này giữ link cũ, không phải một bản yêu cầu cạnh tranh.\n\n'
          f'- [Đọc tài liệu hiện hành]({target}).\n'
          '- [Mục lục SSOT](README.md).\n'
          f'- [Bản gốc nguyên vẹn và lý do lịch sử](history/pre-baseline-1.0/files/docs/{name}).\n\n'
          'Yêu cầu, trạng thái và quyết định hiện tại phải đọc ở tài liệu canonical. '
          'Các phiên bản/thông tin kiểm thử trong bản gốc chỉ đúng với thời điểm cũ.\n')
    path.write_text(text,encoding='utf-8')
print('Updated ten legacy pointers;original bytes preserved in history.')
