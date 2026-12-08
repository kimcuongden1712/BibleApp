"""Make a review board from the actual exported prototype screens."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
screens = root / "design/screens"
items = [
    ("01-reader", "Đọc Kinh Thánh"), ("02-picker", "Chọn đoạn"),
    ("03-search", "Tìm kiếm"), ("04-saved", "Đã lưu"),
    ("05-appearance", "Hiển thị"), ("06-reader-dark", "Đọc tối"),
    ("07-search-empty", "Không có kết quả"), ("08-settings", "Cài đặt"),
]
board = Image.new("RGB", (1752, 1910), "#e9ede5")
draw = ImageDraw.Draw(board)
title = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 40)
label = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 22)
small = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
draw.text((44, 25), "Ngôi lời: Bible Kinh Thánh", font=title, fill="#1f4b3e")
draw.text((45, 78), "MVP / Bản sửa UX v0.3 / 25.10.2026", font=small, fill="#5c6b62")
for i, (name, text) in enumerate(items):
    x, y = 45 + i % 4 * 427, 130 + i // 4 * 880
    draw.text((x, y), f"{i+1:02d}  {text}", font=label, fill="#233a32")
    image = Image.open(screens / f"{name}.png").convert("RGB")
    image.thumbnail((370, 801))
    board.paste(image, (x, y + 44))
board.save(root / "design/mockup-overview.png")
print("Updated design/mockup-overview.png")
