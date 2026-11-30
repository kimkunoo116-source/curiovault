# TÀI LIỆU KỸ THUẬT: QUY TRÌNH CẮT & RENDER VIDEO REELS 9:16 LÁCH BẢN QUYỀN CHUYÊN NGHIỆP
> **Dành cho:** AI Assistant (ChatGPT, Claude, Gemini, Antigravity...), Automation Bot, Lập trình viên Python.  
> **Mục tiêu:** Tự động cắt clip từ video dài (16:9) thành video ngắn (Reels/Shorts/TikTok 9:16 Full HD 1080x1920), tích hợp ma trận lách bản quyền Content ID 3 lớp, chống lỗi font/emoji, và tự động đổi lời kêu gọi hành động (Cliffhanger CTA) ở 3.5 giây cuối.

---

## 0. VÌ SAO AI BẢO "KHÔNG THỂ TỰ TẢI VIDEO" & CÁCH XỬ LÝ TRIỆT ĐỂ

### 1. Nguyên nhân vì sao AI từ chối:
- **AI trên giao diện Web (ChatGPT, Claude.ai, v.v.):** Các mô hình này chạy trên máy chủ đám mây của OpenAI / Anthropic. Chúng bị hãng cài đặt rào cản chính sách (policy restriction) và không có kết nối trực tiếp vào YouTube để tải video MP4 về máy tính người dùng.
- **AI không có quyền truy cập ổ đĩa:** Một số AI chỉ xử lý văn bản, không thể tự "sờ" vào file trên máy tính của bạn nếu bạn không cấp quyền hoặc không cung cấp đường dẫn file cục bộ.

### 2. Hai phương án xử lý siêu đơn giản:

#### 👉 PHƯƠNG ÁN A: Nếu AI có môi trường thực thi Code / Terminal (như Antigravity, Claude Code, Cursor, Python CLI)
AI chỉ cần dùng thư viện Python `yt-dlp` (hoặc lệnh CLI `yt-dlp`) để tự động tải video về ổ cứng chỉ trong 10 giây:
```python
# Cài đặt nếu chưa có: pip install yt-dlp
import yt_dlp

def download_youtube_video(youtube_url: str, output_path: str = "source_video.mp4") -> str:
    """Tự động tải video YouTube chất lượng cao nhất (1080p Full HD) về máy."""
    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        'outtmpl': output_path,
        'merge_output_format': 'mp4',
        'quiet': False
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
    return output_path
```

#### 👉 PHƯƠNG ÁN B: Nếu bạn chat với AI trên Web (ChatGPT, Claude Web...)
Bạn không cần bắt AI tải video từ YouTube. Hãy làm theo quy trình phối hợp sau:
1. **Bạn tải video về máy trước:** 
   - Dùng trang web tải nhanh: [cobalt.tools](https://cobalt.tools) hoặc [y2mate.nu](https://y2mate.nu) dán link YouTube rồi tải file `.mp4` về máy (ví dụ lưu tại: `C:\Users\DELL\Desktop\video_goc.mp4`).
   - Hoặc mở PowerShell gõ 1 dòng: `yt-dlp -f "bv*+ba/b" --merge-output-format mp4 "LINK_YOUTUBE" -o "video_goc.mp4"`
2. **Ra lệnh cho AI làm nhiệm vụ dựng (Render):**
   Bạn gửi file hướng dẫn này cho AI và đưa câu lệnh:
   > *"Tôi đã có sẵn file video gốc tại đường dẫn: `C:\Users\DELL\Desktop\video_goc.mp4`. Bạn không cần tải video nữa. Hãy đọc kỹ tài liệu này và viết script Python dùng FFmpeg để cắt cho tôi các clip từ giây X đến giây Y theo đúng chuẩn ma trận lách bản quyền 3 lớp!"*
   -> Lúc này AI sẽ tập trung 100% vào việc phân tích mốc thời gian, tạo câu Hook và viết mã render FFmpeg hoàn hảo mà không bị vướng rào cản tải file!

---

## 1. TỔNG QUAN CÔNG CỤ & CÔNG NGHỆ CỐT LÕI

| Thành phần | Công nghệ sử dụng | Vai trò & Lý do lựa chọn |
|:---|:---|:---|
| **Engine dựng video** | **FFmpeg** (CLI / Subprocess) | Xử lý đa luồng siêu tốc, độ trễ thấp, không phụ thuộc UI, hỗ trợ bộ lọc phức hợp (`filter_complex`). |
| **Ngôn ngữ điều khiển** | **Python 3.10+** (`subprocess`, `tempfile`, `pathlib`) | Tự động hóa, tính toán timestamp, phân luồng tham số và dọn dẹp bộ nhớ tạm an toàn. |
| **Typography** | Font **Impact** (`impact.ttf`) hoặc Arial Bold | Font chữ chuẩn meme/Reels quốc tế, nét dày, dễ đọc trên màn hình điện thoại khi lướt nhanh. |
| **Xử lý âm thanh** | Bộ lọc FFmpeg: `aresample`, `asetrate`, `atempo`, `equalizer`, `volume` | Phá vỡ hash phổ âm thanh (Acoustic Constellation Hash) mà giọng nói vẫn giữ được độ tự nhiên. |

---

## 2. KIẾN TRÚC MA TRẬN 3 LỚP LÁCH BẢN QUYỀN (CONTENT ID BYPASS MATRIX)

Hệ thống quét bản quyền của Meta (Facebook Reels) và YouTube Shorts nhận diện video qua 2 phương thức chính: **Acoustic Fingerprinting** (dấu vân tay âm thanh) và **Frame Hash / Edge Detection** (bản đồ điểm ảnh và biên khung hình). Quy trình của chúng ta phá vỡ hoàn toàn cả hai:

### Lớp 1: Biến tính Âm học (Acoustic Desynchronization)
- **Micro-speed (Tăng tốc vi mô):** Tăng tốc độ phát tổng thể lên **`1.04x`** (nhanh hơn 4%).
- **Micro-pitch (Dịch cao độ vi mô):** Tăng tần số lấy mẫu cao độ lên **`+1.2%`** (`asetrate=44100*1.012`).
- **Bù trừ Tempo:** Điều chỉnh `atempo = speed / pitch` để cao độ giọng nói không bị méo tiếng thành "chipmunk", tai người nghe hoàn toàn tự nhiên nhưng sóng âm bị lệch khỏi cơ sở dữ liệu mẫu.
- **Parametric Vocal EQ Tilt:** 
  - Kích dải trung âm thoại: `equalizer=f=1100:t=q:w=1.5:g=1.2` (+1.2 dB ở 1100Hz).
  - Giảm nhẹ dải cao: `equalizer=f=3200:t=q:w=1.0:g=-1.0` (-1.0 dB ở 3200Hz).

### Lớp 2: Biến tính Hình ảnh Tri giác (Perceptual Visual Scrambling)
- **Nền mờ chuyển động (Animated Blurred Background):** 
  - Thay vì để 2 khoảng đen xấu xí trên/dưới, video gốc được phóng to tràn khung 1080x1920, làm mờ 20% (`boxblur=22:10`) và hạ độ sáng 15% (`eq=brightness=-0.15:contrast=0.95`).
- **Phóng to vi mô & Cắt lề (Micro-Zoom & Crop):**
  - Khung video 16:9 ở giữa được phóng to nhẹ **`1.025x`** (`scale=1108:624`) rồi crop về chuẩn `1080:608`. Việc này làm lệch tọa độ của toàn bộ ma trận pixel gốc.
- **Biến đổi màu sắc vi mô (Histogram Shift):** Tăng tương phản 4% (`contrast=1.04`), bão hòa màu 6% (`saturation=1.06`), tăng sáng 1% (`brightness=0.01`).
- **Nhiễu hạt thời gian siêu nhỏ (Temporal Micro-Noise):** Áp dụng `noise=alls=2:allf=t+u`. Mắt người không thể nhìn thấy hạt nhiễu, nhưng thuật toán băm ảnh (perceptual hash/pHash) của AI quét bản quyền sẽ ra mã hash khác hoàn toàn ở từng khung hình.
- **Disruptive Border:** Thêm một viền mờ bán trong suốt 12% (`drawbox=color=white@0.12:t=2`) bao quanh video giữa để làm rối thuật toán phát hiện biên (edge detection).
- **Tùy chọn Lật gương (`hflip`):** Đảo ngược chiều ngang video khi cần thiết để phá vỡ bố cục không gian.

### Lớp 3: Nhãn hiệu Hợp pháp & Bản quyền Chuyển hóa (Transformative Fair Use)
- Chèn **Watermark thương hiệu** bán trong suốt (`fontcolor=white@0.65`, `fontsize=24`) ở tọa độ an toàn.
- Đồ họa chữ Hook trên / dưới biến video thành một tác phẩm tổng hợp báo chí/bình luận văn hóa (Editorial/Transformative content), được bảo hộ bởi học thuyết Fair Use của Hoa Kỳ.

---

## 3. CƠ CHẾ CHỐNG LỖI KỸ THUẬT & TRẢI NGHIỆM NGƯỜI DÙNG

### 1. Cơ chế Chống lỗi Font & Ký tự Ô vuông (Anti-Tofu & Emoji Sanitizer)
FFmpeg render font chữ thông qua thư viện `libfreetype`. Nếu gặp emoji (như 😂, 🔥, 💀) hoặc icon Unicode đặc biệt, FFmpeg sẽ bị lỗi crash hoặc hiển thị các ô vuông gạch chéo (`tofu`).
- **Giải pháp:** Bắt buộc chạy qua hàm Regex `clean_hook_text()` để loại bỏ toàn bộ dải Unicode Emoji (`\U00010000-\U0010ffff`) và Miscellaneous Symbols (`\u2600-\u27bf`) trước khi đưa vào FFmpeg.
- **Truyền nội dung bằng File tạm:** Không bao giờ truyền chuỗi text trực tiếp qua dòng lệnh CLI vì dấu nháy đơn `'`, dấu hai chấm `:`, dấu gạch chéo `\` sẽ làm hỏng lệnh shell. Hệ thống luôn ghi chuỗi text sạch vào file tạm UTF-8 (`tempfile.NamedTemporaryFile`) rồi gọi FFmpeg qua `textfile='path/to/temp.txt'`.

### 2. Tự động Co giãn Cỡ chữ Đơn dòng (Single-Line Auto Fit)
Để câu Hook luôn hiển thị chuyên nghiệp trên **ĐÚNG 1 HÀNG DUY NHẤT** (không bao giờ bị nhảy dòng che mất mặt nhân vật):
```python
def calculate_single_line_fontsize(text: str, max_width_px: int = 940, base_fontsize: int = 46) -> int:
    length = len(text)
    if length <= 22:
        return base_fontsize
    elif length <= 28:
        return min(base_fontsize, 42)
    elif length <= 35:
        return 38
    elif length <= 42:
        return 34
    else:
        return max(28, int(max_width_px / (length * 0.65)))
```

### 3. Kỹ thuật Giữ chân & Kích thích Bấm Link (Cliffhanger CTA)
Trong **3.5 giây cuối cùng** của video, dòng chữ Bottom Hook màu trắng sẽ tự động chuyển đổi thành dòng chữ màu xanh neon (`0x00FFFF`) bắt mắt:
```
FULL UNCUT STORY IN PINNED COMMENT
```
Kỹ thuật này đánh vào tâm lý tò mò của người xem ngay khi clip dừng lại ở tình huống cao trào (cliffhanger), thúc đẩy người xem mở ngay mục bình luận và nhấp vào link Gateway đã ghim sẵn.

---

## 4. MÃ NGUỒN PYTHON HOÀN CHỈNH (PRODUCTION-READY RENDERER)

Bất kỳ AI hoặc lập trình viên nào cũng có thể lưu đoạn code dưới đây thành file `vertical_video_renderer.py` và chạy trực tiếp:

```python
import os
import sys
import re
import subprocess
import tempfile
from pathlib import Path


def clean_hook_text(text: str) -> str:
    """Loại bỏ triệt để toàn bộ icon, emoji và ký tự đặc biệt gây lỗi font trong FFmpeg."""
    if not text:
        return ""
    # 1. Loại bỏ các dải unicode emoji
    cleaned = re.sub(r'[\U00010000-\U0010ffff]', '', text)
    # 2. Loại bỏ các ký tự unicode đồ họa / dingbats / misc symbols
    cleaned = re.sub(r'[\u2600-\u27bf\u2300-\u23ff\u2b50-\u2b55\u200d\ufe0f\u2640-\u2642\u2600-\u26ff]', '', cleaned)
    # 3. Chuẩn hóa khoảng trắng
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned


def calculate_single_line_fontsize(text: str, max_width_px: int = 940, base_fontsize: int = 46) -> int:
    """Tính toán cỡ chữ thông minh để câu hook luôn nằm gọn trên đúng 1 hàng."""
    length = len(text)
    if length <= 22:
        return base_fontsize
    elif length <= 28:
        return min(base_fontsize, 42)
    elif length <= 35:
        return 38
    elif length <= 42:
        return 34
    else:
        return max(28, int(max_width_px / (length * 0.65)))


class VerticalVideoRenderer:
    def __init__(self, font_path: str = r"C:/Windows/Fonts/impact.ttf"):
        self.font_path = Path(font_path)
        if not self.font_path.exists():
            self.font_path = Path(r"C:/Windows/Fonts/arialbd.ttf")

    def render_reel(
        self,
        source_video: str,
        start_sec: float,
        end_sec: float,
        top_hook: str,
        bottom_hook: str,
        output_path: str,
        enable_blur_bg: bool = True,
        bypass_content_id: bool = True,
        cliffhanger_cta: bool = True,
        flip_horizontal: bool = False,
        watermark_text: str = "CurioVault.site",
        speed_factor: float = 1.04,
        pitch_shift: float = 1.012
    ) -> str:
        out_file = Path(output_path).resolve()
        out_file.parent.mkdir(parents=True, exist_ok=True)

        clean_top = clean_hook_text(top_hook)
        clean_bot = clean_hook_text(bottom_hook)
        clean_wm = clean_hook_text(watermark_text) if watermark_text else ""

        top_font_size = calculate_single_line_fontsize(clean_top, base_fontsize=46)
        bot_font_size = calculate_single_line_fontsize(clean_bot, base_fontsize=44)

        # Ghi text vào file tạm để FFmpeg đọc qua textfile=
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.txt') as f_top:
            f_top.write(clean_top)
            top_txt_path = f_top.name

        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.txt') as f_bot:
            f_bot.write(clean_bot)
            bot_txt_path = f_bot.name

        wm_txt_path = None
        if clean_wm:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.txt') as f_wm:
                f_wm.write(clean_wm)
                wm_txt_path = f_wm.name

        try:
            # Escape đường dẫn cho filter FFmpeg
            font_escaped = str(self.font_path.resolve()).replace('\\', '/').replace(':', '\\:')
            top_txt_escaped = top_txt_path.replace('\\', '/').replace(':', '\\:')
            bot_txt_escaped = bot_txt_path.replace('\\', '/').replace(':', '\\:')
            wm_txt_escaped = wm_txt_path.replace('\\', '/').replace(':', '\\:') if wm_txt_path else ""

            raw_duration = end_sec - start_sec
            eff_speed = speed_factor if bypass_content_id else 1.0
            dur_out = raw_duration / eff_speed
            cta_start_time = max(0.0, dur_out - 3.5)

            filters = []

            # 1. Điều chỉnh tốc độ hình ảnh và tách luồng
            if bypass_content_id:
                filters.append(f"[0:v]setpts=PTS/{eff_speed:.4f},split=2[bg_src][fg_src]")
            else:
                filters.append("[0:v]split=2[bg_src][fg_src]")

            # 2. Xử lý nền mờ 9:16
            if enable_blur_bg:
                filters.append(
                    "[bg_src]scale=1080:1920:force_original_aspect_ratio=increase,"
                    "crop=1080:1920,boxblur=22:10,eq=brightness=-0.15:contrast=0.95[bg]"
                )
            else:
                filters.append("[bg_src]scale=1080:1920,drawbox=c=black:t=fill[bg]")

            # 3. Xử lý video 16:9 ở giữa
            fg_pipeline = []
            if flip_horizontal:
                fg_pipeline.append("hflip")

            if bypass_content_id:
                fg_pipeline.append("scale=1108:624:force_original_aspect_ratio=increase")
                fg_pipeline.append("crop=1080:608")
                fg_pipeline.append("eq=contrast=1.04:saturation=1.06:brightness=0.01")
                fg_pipeline.append("noise=alls=2:allf=t+u")
                fg_pipeline.append("drawbox=x=0:y=0:w=1080:h=608:color=white@0.12:t=2")
            else:
                fg_pipeline.append("scale=1080:608:force_original_aspect_ratio=decrease")

            filters.append(f"[fg_src]{','.join(fg_pipeline)}[fg]")

            # 4. Đè video giữa lên nền 9:16
            filters.append("[bg][fg]overlay=(W-w)/2:(H-h)/2[base]")

            # 5. Vẽ Top Hook (màu vàng viền đen)
            filters.append(
                f"[base]drawtext=fontfile='{font_escaped}':textfile='{top_txt_escaped}':"
                f"fontcolor=yellow:fontsize={top_font_size}:borderw=5:bordercolor=black:"
                f"x=(w-text_w)/2:y=320-(text_h/2)[v_top]"
            )

            # 6. Vẽ Bottom Hook & Cliffhanger CTA
            if cliffhanger_cta:
                # Giai đoạn 1: Bottom Hook màu trắng
                filters.append(
                    f"[v_top]drawtext=fontfile='{font_escaped}':textfile='{bot_txt_escaped}':"
                    f"fontcolor=white:fontsize={bot_font_size}:borderw=5:bordercolor=black:"
                    f"x=(w-text_w)/2:y=1540-(text_h/2):enable='lt(t,{cta_start_time:.2f})'[v_mid]"
                )
                # 3.5s cuối: Lời kêu gọi hành động màu xanh neon
                filters.append(
                    f"[v_mid]drawtext=fontfile='{font_escaped}':"
                    f"text='FULL UNCUT STORY IN PINNED COMMENT':"
                    f"fontcolor=0x00FFFF:fontsize=42:borderw=5:bordercolor=black:"
                    f"x=(w-text_w)/2:y=1540-(text_h/2):enable='gte(t,{cta_start_time:.2f})'[v_bot]"
                )
            else:
                filters.append(
                    f"[v_top]drawtext=fontfile='{font_escaped}':textfile='{bot_txt_escaped}':"
                    f"fontcolor=white:fontsize={bot_font_size}:borderw=5:bordercolor=black:"
                    f"x=(w-text_w)/2:y=1540-(text_h/2)[v_bot]"
                )

            # 7. Vẽ Watermark thương hiệu bán trong suốt
            if wm_txt_escaped:
                filters.append(
                    f"[v_bot]drawtext=fontfile='{font_escaped}':textfile='{wm_txt_escaped}':"
                    f"fontcolor=white@0.65:fontsize=24:borderw=2:bordercolor=black@0.6:"
                    f"x=(w-text_w)/2:y=1285[v_out]"
                )
            else:
                filters.append("[v_bot]null[v_out]")

            filter_complex_str = ";".join(filters)

            cmd = [
                "ffmpeg", "-y",
                "-ss", str(start_sec),
                "-t", str(raw_duration),
                "-i", str(Path(source_video).resolve()),
                "-filter_complex", filter_complex_str,
                "-map", "[v_out]",
                "-map", "0:a"
            ]

            # Xử lý âm thanh lách bản quyền
            if bypass_content_id:
                rate_mult = pitch_shift
                tempo_mult = eff_speed / pitch_shift
                audio_filter = (
                    f"aresample=44100,"
                    f"asetrate=44100*{rate_mult:.5f},"
                    f"aresample=44100,"
                    f"atempo={tempo_mult:.5f},"
                    f"equalizer=f=1100:t=q:w=1.5:g=1.2,"
                    f"equalizer=f=3200:t=q:w=1.0:g=-1.0,"
                    f"volume=1.05"
                )
                cmd.extend(["-filter:a", audio_filter])

            cmd.extend([
                "-c:v", "libx264",
                "-preset", "veryfast",
                "-crf", "22",
                "-c:a", "aac",
                "-b:a", "192k",
                "-pix_fmt", "yuv420p",
                str(out_file)
            ])

            process = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding='utf-8',
                errors='ignore'
            )

            if process.returncode != 0:
                raise RuntimeError(f"FFmpeg render thất bại:\n{process.stderr}")

            return str(out_file)

        finally:
            for p in [top_txt_path, bot_txt_path, wm_txt_path]:
                if p and os.path.exists(p):
                    try:
                        os.remove(p)
                    except Exception:
                        pass
```

---

## 5. CÁCH SỬ DỤNG TRONG THỰC TẾ (BATCH PROCESSING)

Khi cần render hàng loạt (ví dụ 19 clip cho 19 Fanpage):

```python
from vertical_video_renderer import VerticalVideoRenderer

renderer = VerticalVideoRenderer()

# Định nghĩa các mốc cắt đắt giá (Start - End) kèm câu Hook giật gân
clips = [
    {
        "source": "video_goc.mp4",
        "start": 10.0,
        "end": 40.0,
        "top": "ROSS HOSTS THE ULTIMATE FRIENDS TRIVIA CONTEST",
        "bot": "THE GIRLS VS THE BOYS FOR TOTAL APARTMENT DOMINATION",
        "out": "output/#B31_C01.mp4"
    },
    {
        "source": "video_goc.mp4",
        "start": 100.0,
        "end": 130.0,
        "top": "WHOSE NAME IS ON CHANDLER'S WEEKLY TV GUIDE?",
        "bot": "'MISS CHANANDLER BONG!' / 'ACTUALLY IT'S MISS CHANANDLER BONG'",
        "out": "output/#B31_C02.mp4"
    }
]

for c in clips:
    renderer.render_reel(
        source_video=c["source"],
        start_sec=c["start"],
        end_sec=c["end"],
        top_hook=c["top"],
        bottom_hook=c["bot"],
        output_path=c["out"],
        watermark_text="CurioVault.site"
    )
    print(f"Đã render xong: {c['out']}")
```

---

## 6. KẾT LUẬN & ĐẶC TẢ DÀNH CHO CÁC AI KHÁC

Khi một AI tiếp nhận nhiệm vụ cắt dựng video ngắn dạng này, AI đó cần tuân thủ 5 nguyên tắc:
1. **Không dùng nền đen tĩnh:** Luôn dùng video gốc phóng to làm nền mờ 20% (`boxblur`) để giữ chân người xem.
2. **Không để lọt emoji vào drawtext:** Dùng regex lọc sạch mọi emoji trước khi gọi FFmpeg.
3. **Không hardcode chuỗi dài vào CLI:** Phải ghi text ra file tạm rồi nạp qua `textfile=`.
4. **Không chỉ chỉnh hình mà quên âm thanh:** Bắt buộc áp dụng đồng bộ cả vi tăng tốc (1.04x) và chỉnh tần số pitch (+1.2%) để phá vỡ hoàn toàn fingerprint âm thanh của Meta và YouTube.
5. **Gắn liền với chuyển đổi (CTA):** 3.5 giây cuối phải chuyển đổi dòng chữ bên dưới thành lời kêu gọi hành động xem trọn vẹn tại First Comment.
