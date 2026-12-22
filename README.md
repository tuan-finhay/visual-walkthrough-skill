<div align="center">

<img src="docs/images/icon.svg" alt="" width="96" height="96">

# visual-walkthrough

**Skill cho Claude: biến một hệ thống, luồng xử lý hay quy trình thành trang giải thích từng bước, có hình isometric chuyển động.**

**Tiếng Việt** · [English](README.en.md)

[![skills.sh](https://skills.sh/b/tuan-finhay/visual-walkthrough-skill)](https://www.skills.sh/tuan-finhay/visual-walkthrough-skill/visual-walkthrough)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-1f5a41)](SKILL.md)
![Output: single HTML file](https://img.shields.io/badge/output-single%20HTML%20file-2f7d5b)
![Runtime dependencies: none](https://img.shields.io/badge/runtime%20deps-none-2f7d5b)
![UI: vi | en](https://img.shields.io/badge/UI-vi%20%7C%20en-eda93a)
[![License: MIT](https://img.shields.io/badge/license-MIT-2f7d5b)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/tuan-finhay/visual-walkthrough-skill)](../../commits)

[Cài đặt](#cài-đặt) · [Cách dùng](#cách-dùng) · [Tạo course](#tạo-course-nhiều-bài) · [Cấu trúc repo](#cấu-trúc-repo)

<img src="docs/images/demo.gif" alt="Bài mẫu The trip of one request chạy qua 5 bước, từ browser tới database" width="860">

</div>

## Skill này làm gì

Người đọc bấm qua khoảng 5 đến 10 bước ngắn. Cả bài chỉ dùng một khung cảnh, mỗi bước thêm vật thể, di chuyển camera và cho thấy điều đang xảy ra, nên người đọc không phải làm quen lại với một hình mới.

- **Một file HTML duy nhất.** Mở thẳng từ ổ đĩa, không cần server hay build.
- **18 vật thể có sẵn**: server, database, queue, phone, building, person, coins…
- **Chuyển động có ý nghĩa**: packet chạy theo đường nối, server bận, request bị từ chối, điện thoại rung.
- **Sẵn cho người đọc**: giao diện sáng và tối, màn hình điện thoại, phím tắt, URL riêng cho từng bước.
- **Bám bằng chứng**: khi giải thích hệ thống thật, skill yêu cầu Claude dẫn từng hop về code hoặc tài liệu và ghi rõ phần nào là suy luận.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/demo-dark.png">
  <img src="docs/images/demo-light.png" alt="Bước 3 của bài mẫu: load balancer chia request cho hai app server">
</picture>

## Cài đặt

### Qua skills.sh (khuyên dùng)

Skill có trên [skills.sh](https://www.skills.sh/tuan-finhay/visual-walkthrough-skill/visual-walkthrough). Cài cho Claude Code bằng một lệnh, cần Node.js 22.20 trở lên:

```bash
npx skills add tuan-finhay/visual-walkthrough-skill -g -a claude-code
```

Bỏ `-g` để cài riêng cho project đang mở. Bỏ `-a claude-code` để chọn agent khác như Cursor hay Codex.

Cập nhật lên bản mới:

```bash
npx skills update visual-walkthrough -g
```

### Bằng git

Clone vào thư mục skill cá nhân của Claude Code:

```bash
git clone https://github.com/tuan-finhay/visual-walkthrough-skill.git ~/.claude/skills/visual-walkthrough
```

Muốn cả team dùng chung trong một repo, chép các file vào `.claude/skills/visual-walkthrough/` của repo đó rồi commit.

Cập nhật bản cài bằng git:

```bash
git -C ~/.claude/skills/visual-walkthrough pull
```

## Cách dùng

Nhờ Claude bằng lời bình thường, hoặc gọi thẳng `/visual-walkthrough`:

```text
Làm trang walkthrough giải thích luồng đăng nhập OAuth cho dev mới
```

```text
Đọc code trong repo này rồi giải thích trực quan một đơn hàng đi từ API tới database
```

Khi xem trang:

| Thao tác | Tác dụng |
|---|---|
| `←` `→` | Lùi, tiến một bước |
| `Space` | Tạm dừng chuyển động |
| `#/3` ở cuối URL | Mở thẳng bước 3 |

Muốn xem thử trước khi cài, tải [`assets/template.html`](assets/template.html) về và mở bằng browser. Đó là bài mẫu trong ảnh trên.

## Tạo course nhiều bài

Một course là một thư mục gồm các bài HTML và một file `course.json`. Script dưới đây đồng bộ engine, màu, menu và link giữa các bài, rồi sinh trang `index.html`:

```bash
python3 scripts/sync_course.py <course-dir>
python3 scripts/sync_course.py <course-dir> --check   # chỉ báo khác biệt, không ghi file
```

Script cần Python 3, và Node để tự đọc tiêu đề cùng số bước của từng bài. Định dạng `course.json` nằm ở mục Courses trong [`references/scene-api.md`](references/scene-api.md).

## Cấu trúc repo

| Đường dẫn | Nội dung |
|---|---|
| [`SKILL.md`](SKILL.md) | Quy trình Claude làm theo: chốt bài học, outline, dựng cảnh, tự kiểm |
| [`references/scene-api.md`](references/scene-api.md) | Tra cứu vật thể, đường nối, chuyển động, xử lý sự cố |
| [`assets/template.html`](assets/template.html) | Engine kèm một bài mẫu chạy được |
| [`assets/course.html`](assets/course.html) | Mẫu trang index của course |
| [`scripts/sync_course.py`](scripts/sync_course.py) | Đồng bộ các trang trong một course |
| [`docs/images/`](docs/images) | Ảnh dùng trong README và khi share link |

## Giấy phép

Phát hành theo giấy phép [MIT](LICENSE).
