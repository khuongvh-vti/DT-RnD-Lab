#!/bin/bash
# Đồng bộ repo DT-RnD-Lab trên Mac với GitHub – CHẠY MỘT LẦN.
#
# Vì sao cần: trên Mac, git vẫn đứng ở commit thứ 3 (05/11/2026) còn code được cập nhật bằng cách chép file,
# nên mọi lần `git push` tự động sau chu kỳ 3 ngày đều thất bại → báo cáo của Qwen chỉ nằm trên máy.
# Script này: sao lưu → dời con trỏ git về origin/main (không xoá file nào) → lấy code mới nhất →
# GIỮ báo cáo chu kỳ, trạng thái module và dữ liệu local → commit + push.
set -e
cd "$(dirname "$0")/.."
ROOT=$(pwd)
TS=$(date +%Y%m%d_%H%M)
BK="$ROOT/../DT-RnD-Lab_backup_$TS"

echo "1/6 Sao lưu config/ và reports/ → $BK"
mkdir -p "$BK"
cp -R config reports "$BK"/

echo "2/6 Lấy lịch sử mới nhất từ GitHub"
git fetch origin

echo "3/6 Dời con trỏ git về origin/main (giữ nguyên mọi file đang có)"
git reset --mixed origin/main

echo "4/6 Lấy code + báo cáo mới nhất từ GitHub (giữ config/modules.yaml và reports/cycles của máy)"
for p in lab app dtlab.py tests scripts web requirements.txt README.md .gitignore "Mo DT-RnD-Lab.command" \
         config/settings.yaml config/team.yaml config/web_sources.yaml config/news.yaml reports library; do
  git checkout origin/main -- "$p" 2>/dev/null || echo "   (bỏ qua $p)"
done
# báo cáo chu kỳ local có thể bị ghi đè bởi bản đã đẩy lên GitHub từ chính máy này (nội dung giống nhau) → khôi phục từ sao lưu
cp -R "$BK/reports/cycles/." reports/cycles/
git ls-files -d | while IFS= read -r f; do git checkout -- "$f"; done

echo "5/6 Commit báo cáo chu kỳ Qwen + trạng thái module"
git add config/modules.yaml reports/cycles
git commit -m "Đồng bộ báo cáo chu kỳ Qwen local và trạng thái module ($TS)" || echo "   (không có gì mới để commit)"

echo "6/6 Push lên GitHub"
if git push origin HEAD:main; then
  echo "✓ Xong. Từ nay mỗi chu kỳ 3 ngày sẽ tự push."
else
  echo "✗ Push lỗi. Kiểm tra đăng nhập GitHub: chạy 'gh auth login' (hoặc tạo Personal Access Token) rồi chạy lại: git push origin HEAD:main"
fi
git status --short | head -20
echo "Sao lưu vẫn ở: $BK (xoá khi đã kiểm tra xong)"
echo "Tiếp theo: ollama pull qwen3-embedding:0.6b && python3 dtlab.py ingest && python3 dtlab.py doctor"
