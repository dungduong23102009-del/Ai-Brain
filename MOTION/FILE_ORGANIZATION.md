# Motion — quy chuẩn tổ chức file và project

Phạm vi: global, áp dụng cho mọi phong cách video. Mục tiêu là tìm được đúng nguồn, revision, asset, handoff và bản xuất mà không làm hỏng đường dẫn hoặc mất lịch sử.

## 1. Phân lớp workspace

| Vị trí | Trách nhiệm |
|---|---|
| `src/` | Source code, renderer, component và logic dùng chung. |
| `tools/` | CLI, script vận hành và công cụ kiểm tra. |
| `docs/` | Kiến trúc và quy trình dùng chung; không chứa brief riêng video. |
| `projects/<project-id>/` | Tài liệu, asset và dữ liệu riêng của một video. |
| `library/` | Asset dùng chung đã có registry, nguồn và quyền tái sử dụng. |
| `public/assets/production/` | Staging có thể tái tạo cho renderer; không phải kho lưu bản gốc. |
| `out/<project-id>/<render-id>/` | Render ứng viên, log, metadata và snapshot đầu vào. |
| `dist/`, `node_modules/` | Build output và dependency sinh tự động; không sửa tay. |

Các thư viện SFX/tham chiếu legacy có thể giữ nguyên vị trí nếu script đang tham chiếu. Chỉ chuyển chúng sau khi rà dependency.

## 2. Cấu trúc project chuẩn

```text
projects/<project-id>/
  README.md
  project.json
  project.md
  brief.md
  sources.json
  scripts/
  storyboards/
  scenes/<scene-id>/
  assets/
    registry.json
    images/
    video/
    audio/
    models/
    fonts/
  audio/
    voice/
    music/
    sfx/
    timing-vNN.json
  timeline/
  handoffs/<task-id>/
  reports/
  experiments/       # optional
  archive/           # optional, only after dependency checks
```

Chỉ tạo thư mục con khi có nội dung. CLI scaffold hiện có là điểm khởi đầu; tạo thư mục bổ sung khi module tương ứng bắt đầu. Render cuối không đặt trong project source: dùng `out/<project-id>/<render-id>/`. Shared assets ở `library/`; assets riêng video ở project registry. Mỗi project phải có README/index chỉ ra trạng thái, revision hiện hành, bản được duyệt và đường dẫn QA/delivery.

## 3. Quy ước tên và revision

- Thư mục và ID mới dùng `kebab-case`; không đổi tên nguồn bên ngoài nếu cần giữ provenance.
- Dùng revision ổn định `v01`, `v02`... cho script, storyboard, scene spec, timeline, timing, report và deliverable.
- Tránh tên mơ hồ `final-final`, `new2`, `latest-fixed`. Trạng thái được ghi trong README/manifest: `draft`, `review`, `approved`, `superseded`, `released`.
- Không ghi đè bản đã duyệt. Tạo revision mới và giữ lại bản trước để truy vết.
- Markdown là tài liệu cho người đọc; JSON là manifest/spec/timeline/registry có cấu trúc.
- Mỗi asset production phải có ID, revision, role (`source`, `render`, `proxy`), checksum, provenance và rights. Phân biệt media gốc, media xử lý, proxy và bản phát hành.

## 4. Đặt file đúng nơi

- Brief, script, storyboard, scene spec và research nằm trong project tương ứng.
- Handoff theo task nằm trong `handoffs/<task-id>/`; không rải prompt/log ở project root.
- Voice, music, SFX và timing nằm trong `audio/`; take nguồn không bị ghi đè bởi take đã xử lý.
- Preview gắn với scene/module. Render ứng viên có render ID riêng dưới `out/`.
- Thử nghiệm module có thư mục `experiments/<module>-vNN/` hoặc ở thư mục module tương ứng; không rải file tạm ở root.
- Shared asset chỉ được đưa vào `library/` khi đã kiểm tra quyền tái sử dụng và đăng ký provenance.

## 5. Quy trình dọn dẹp và migration

1. Inventory trước: file/folder, loại, dung lượng, thời gian sửa, checksum khi phù hợp.
2. Đọc project README/manifest, task state, agent handoff và asset registry; xác định bản đang dùng và bản đã duyệt.
3. Kiểm tra tiến trình render, owner của lock và task còn chạy. Lock cũ không tự động đồng nghĩa lock rác.
4. Tìm mọi path reference trong source code, script, JSON, manifest, registry và task contract.
5. Không xóa file chỉ vì cũ, trùng tên hoặc không rõ tác dụng. Không di chuyển hàng loạt chỉ để làm cây thư mục gọn.
6. Khi migration cần thiết, backup hoặc có phương án rollback; chuyển theo nhóm nhỏ; cập nhật mọi reference; xác minh checksum và chạy validator/typecheck/render smoke test phù hợp.
7. Cập nhật README/index sau mỗi đợt; ghi rõ moved, retained, superseded và unresolved. Không tuyên bố migration hoàn tất nếu chưa kiểm tra đường dẫn.
8. Bảo vệ `.env`, token, credential, dữ liệu cá nhân, script riêng và asset chưa được phép phân phối. Không đưa chúng lên repo công khai.

## 6. Dự án legacy

Không ép project cũ vào cấu trúc mới bằng một lần di chuyển lớn. Trước tiên thêm README/index phân loại các thư mục theo revision, module, agent handoff, voice, caption, delivery và archive. Giữ nguyên path cho đến khi dependency được kiểm tra. Chỉ migrate từng phần có thể kiểm chứng; bảo toàn toàn bộ bản duyệt và lịch sử.

## 7. Kiểm tra trước bàn giao

- Có README/index và một nguồn sự thật cho trạng thái/revision được chọn.
- Không có file production mới rơi ở workspace root hoặc project root ngoài các file điều khiển.
- Registry, checksum, provenance, rights và path hợp lệ.
- Handoff và QA report trỏ đúng revision.
- Các lệnh validator/typecheck cần thiết đã chạy; phần chưa chạy phải ghi rõ.

## 8. Tách nhật ký video khỏi Ai-Brain
Báo cáo lỗi, feedback, timestamp, log render, trạng thái sửa, thoại và handoff của từng video ở `projects/<project-id>/reports/` hoặc `handoffs/` trong workspace riêng. Không đồng bộ sang Ai-Brain kể cả dưới dạng case ẩn danh. Chỉ đưa quy tắc tái sử dụng vào kho theo [LEARNING_PROTOCOL.md](LEARNING_PROTOCOL.md).
