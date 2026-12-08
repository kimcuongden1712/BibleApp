"""Render local review documents from canonical inputs. Never publish or build apps."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'docs/releases/1.0.0'


def render():
    store = json.loads((SOURCE / 'store-listing.vi.json').read_text('utf-8'))
    limits = {'title': 30, 'short_description': 80, 'full_description': 4000}
    for field, limit in limits.items():
        if not 0 < len(store[field]) <= limit:
            raise ValueError(f'{field} exceeds {limit} characters')
    text = '# Nội dung trang Google Play — tiếng Việt\n\n'
    text += 'Bản dự thảo để review/copy; nguồn duy nhất là store-listing.vi.json. Sinh bằng scripts/release/prepare_metadata.py. Chưa upload, chưa duyệt chính văn/quyền.\n\n'
    for field, label in [('title', 'Tên ứng dụng'), ('short_description', 'Mô tả ngắn'), ('full_description', 'Mô tả đầy đủ')]:
        text += f'## {label} ({len(store[field])}/{limits[field]} ký tự)\n\n{store[field]}\n\n'
    text += '## Thông tin điền kèm\n\n'
    text += '- Developer: Dev7Jobs; ngôn ngữ vi; thị trường Việt Nam; đối tượng mục tiêu18+. IARC chưa xác định.\n'
    text += '- Category đề xuất: Sách và tài liệu tham khảo. Giá đề xuất: miễn phí.\n'
    text += '- Support/privacy: anhtt.coder@gmail.com; policyURL chưa có.\n'
    text += '- Không quảng bá VIE1934, bản quyền Public Domain, voice/audio/AI/sync/thói quen khi chưa có trong release.\n\n'
    text += '## Hướng dẫn reviewer dự kiến\n\nMở app vào Đọc, không cần đăng nhập. Dùng Chọn đoạn để chọn sách/chương/câu; Tìm kiếm hỗ trợ từ khóa và địa chỉ; chạm câu để lưu dấu trang. Cài đặt → Góp ý chỉ hiển thị email liên hệ, không có form gửi. Mọi tác vụ đọc/tìm/lưu chạy offline với gói nội dung hợp lệ. Đối chiếu lại trên AAB thực trước khi điền Console.\n\n'
    text += '## Ảnh cửa hàng cần hoàn tất\n\nIcon512×512PNG; featuregraphic1024×500; tối thiểu2ảnh điện thoại đúng chuẩn Google, khuyến nghị4ảnh: Đọc, Tìm kiếm, Đã lưu, Hiển thị. Dùng ảnh bảnrelease thật sau khi đủ quyềnchínhvăn. Các ảnhdebug cũ có Bản nội bộ chỉ dùng tham khảo, chưa là bộasset public.\n'
    (SOURCE / 'store-listing.vi.md').write_text(text, encoding='utf-8')
    markdown = (SOURCE / 'privacy-policy.vi.md').read_text('utf-8')
    chunks = []
    for block in markdown.strip().split('\n\n'):
        if block.startswith('# '):
            chunks.append('<h1>' + html.escape(block[2:]) + '</h1>')
        elif block.startswith('## '):
            chunks.append('<h2>' + html.escape(block[3:]) + '</h2>')
        else:
            chunks.append('<p>' + html.escape(re.sub(r'\*\*([^*]+)\*\*', r'\1', block)) + '</p>')
    document = '''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Chính sách quyền riêng tư — Ngôi lời</title><style>body{margin:0;background:#f7f4ed;color:#233a32;font:18px/1.7 system-ui,sans-serif}main{max-width:820px;margin:auto;padding:32px 24px 64px}h1{font-size:30px;line-height:1.3}h2{font-size:23px;margin-top:32px}p{overflow-wrap:anywhere}p:first-of-type{background:#fff0ce;border-left:4px solid #967432;padding:16px}footer{font-size:14px;color:#5c6b62;margin-top:32px}</style><main>'''
    document += '\n'.join(chunks) + '<footer>Bản review local. Nguồn: docs/releases/1.0.0/privacy-policy.vi.md. Chưa công khai.</footer></main></html>\n'
    (ROOT / 'release').mkdir(exist_ok=True)
    (ROOT / 'release/privacy-policy.html').write_text(document, encoding='utf-8')
    return {field: len(store[field]) for field in limits}


if __name__ == '__main__':
    print(json.dumps({'status': 'rendered_local_drafts', 'character_counts': render()}, ensure_ascii=False))
