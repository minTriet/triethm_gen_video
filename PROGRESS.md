# Tiến độ video training (gộp 1 video)

Nguồn: Prompt_Video_Training_Kho_Kho.md (đã chép vào `source/`) · Quyết định: OUTLINE.md §4–5 · Nhân vật: design/model-sheet-v2.png (đã duyệt)
Bản 30s đầu: đã duyệt (video/renders/video-30s-v1.mp4).

Generator: `python3 tools/build_full.py` → thư mục `video/`. Render: `cd video && node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o renders/<tên>.mp4`

| Phần | Trạng thái |
| --- | --- |
| Khung dựng (timeline theo phụ đề, chapter, Ghi nhớ, captions, sfx ≥4s) | xong |
| Phần 1 – Tổng quan kho | xong |
| Phần 2 – Nhập hàng & Cất hàng | xong (tools/parts.py) |
| Phần 3 – Đơn hàng, Allocate & Châm hàng | xong |
| Phần 4 – Pick chẵn & lẻ | xong |
| Phần 5 – Kiểm hàng & Bàn giao + Tổng kết | xong |
| Check + review + render bản đầy đủ | xong: video/renders/van-hanh-kho-kho-full-v1.mp4 (5:09, 1080p) |

## Đối chiếu với file gốc
Mọi cảnh, bước, nhãn và câu thoại (dùng nguyên văn làm phụ đề) của Tập 1–5 đều có trong video.
Khác biệt có chủ đích: gộp 1 video, thẻ chương thay màn mở/kết từng tập; không giọng đọc; nhịp đọc 1.3×;
sound effect thưa (≥ 4 s); mã hàng/vị trí/cửa hàng/số lượng là minh họa.

# Video quy trình toàn kho CXAD

Nguồn: `source/Prompt_Video_Quy_trinh_toan_kho_CXAD.md` (v2, đã xác nhận) · Nhân vật: skill `nhan-vat-kho` (model v3)
Generator: `python3 tools/build_cxad.py` (Phần 2–4 + kết trong `tools/build_cxad_2.py`, thành phần dùng chung `tools/cxad_kit.py`) → thư mục `video-cxad/`.
Render: `cd video-cxad && node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o renders/<tên>.mp4`

| Phần | Trạng thái |
| --- | --- |
| Mở đầu + 3 khu (đông / chill / khô) | xong |
| Phần 1 – Nhập & Putaway (02F, bước 1–11) | xong |
| Phần 2 – Lấy hàng gộp theo xe (04K.1, bước 1–9) | xong |
| Phần 3 – Chia hàng theo DO (04K.2, bước 1–3) | xong |
| Phần 4 – Kiểm & Bàn giao (04K.3, bước 1–5) + kết | xong |
| Check | qua (0 lỗi) |
| Render bản đầy đủ | v1: video-cxad/renders/quy-trinh-kho-cxad-full-v1.mp4 · v2 (phụ đề quy đổi bằng số, nhãn LPN + mã vị trí to hơn): quy-trinh-kho-cxad-full-v2.mp4 · v3 (ô điều kiện khớp mũi tên): quy-trinh-kho-cxad-full-v3.mp4 |

# Video demo TMS (tiếng Anh, có giọng đọc)

Nguồn: `source/TMS_demo_script.md` · Nhân vật: `design/model-tms.png` (đã duyệt) · Giọng đọc: Kokoro `am_michael` (đã chọn)
1. `python3 tools/tms_audio.py voice` (cần `pip install kokoro-onnx soundfile numpy`): giọng đọc từng câu + `tools/tms_timing.json`
   Đọc lại một cảnh: `voice 7`. Sau khi đổi giọng đọc: `python3 tools/tms_audio.py words` (cần `faster-whisper`) để lấy mốc từng từ cho phụ đề, và sửa `SUBS` trong `tools/build_tms.py`
2. `python3 tools/build_tms.py`: dựng `video-tms/`, in tổng thời lượng TOTAL
3. `python3 tools/tms_audio.py music <TOTAL>`: nhạc nền tự tổng hợp
4. `cd video-tms && node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o renders/<tên>.mp4`
5. Tăng âm lượng lên khoảng -16 LUFS: `ffmpeg -i in.mp4 -c:v copy -af "volume=4.6dB,alimiter=limit=0.84:level=false,aresample=48000" -c:a aac -b:a 192k out.mp4`

Hình vẽ dùng chung: `tools/tms_kit.py`. Mã đơn, khách hàng, địa chỉ, số tiền, số lượng là minh họa.

| Phần | Trạng thái |
| --- | --- |
| 15 cảnh (cảnh gom nhóm mang mã s15, phát thứ 3) | xong |
| Check | qua (0 lỗi) |
| Render | v1: video-tms/renders/tms-demo-v1.mp4 (2:24, 1080p) · v2 (cảnh 7: gom chuyến theo lat/long, gợi ý số xe và cỡ xe, tự động / thủ công; thêm phụ đề): tms-demo-v2.mp4 (2:37) · v3 (WMS gom nhóm đơn, TMS thừa kế; NVGH và tài xế là hai người, NVGH giao hàng cho tài xế; một tài xế chở nhiều trip): tms-demo-v3.mp4 (2:44) · v4 (khớp nội dung slide: gom theo NVGH, MDO, Ready to ship, phương án chi phí thấp nhất, xe tải giao thẳng cho khách, đối soát COD): tms-demo-v4.mp4 (3:11), phụ đề rời video-tms/subtitles.srt |
