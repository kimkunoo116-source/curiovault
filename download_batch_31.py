import os, subprocess

temp_dir = r"d:\tạo web miễn phí hosting\temp_videos"
os.makedirs(temp_dir, exist_ok=True)

quiz_mp4 = os.path.join(temp_dir, "friends_quiz.mp4")
if not os.path.exists(quiz_mp4):
    print("Downloading Quiz video...")
    cmd = ["python", "-m", "yt_dlp", "--no-check-certificates", "-f", "bestvideo[height<=720]+bestaudio/best[height<=720]", "-o", quiz_mp4, "https://www.youtube.com/watch?v=v1xXlxDHWPU"]
    subprocess.run(cmd, check=True)

break_mp4 = os.path.join(temp_dir, "friends_break.mp4")
if not os.path.exists(break_mp4):
    print("Downloading Break video...")
    cmd = ["python", "-m", "yt_dlp", "--no-check-certificates", "-f", "bestvideo[height<=720]+bestaudio/best[height<=720]", "-o", break_mp4, "https://www.youtube.com/watch?v=6OHTvBhwHdo"]
    subprocess.run(cmd, check=True)

print("Downloaded both videos successfully!")
