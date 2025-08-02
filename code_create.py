import os
import re
import html  # HTMLエスケープ用
import sys

# ナチュラルソート用の関数
def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

# インデックス部分を削除する関数
def remove_index_prefix(video_title):
    pattern = r"^\d+[-_\s]*"  # インデックスと後続のハイフン、アンダースコア、スペースを削除
    return re.sub(pattern, '', video_title)

# トークン数を制限する関数
def truncate_title_by_tokens(title, max_tokens=47):
    truncated = []
    current_tokens = 0
    for char in title:
        char_tokens = 1 if re.match(r'[a-zA-Z0-9\s]', char) else 2
        if current_tokens + char_tokens > max_tokens:
            truncated.append("...")
            break
        truncated.append(char)
        current_tokens += char_tokens
    return ''.join(truncated)

# フォルダのパスを設定
folder_name = sys.argv[1] if len(sys.argv) > 1 else "default_folder"

img_folder = f"C:/Develop_trainning/{folder_name}/img"
video_folder = f"C:/Develop_trainning/{folder_name}/video"

# HTMLのヘッダー部分
html_header = """<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YouTube風の関連動画</title>
    <link rel="stylesheet" href="styles.css"> <!-- CSSの読み込み -->
</head>
<body>
    <div class="main-content">
        <!-- メイン動画プレイヤー -->
        <div class="video-player">
            <video id="myVideo" controls>
                {main_video_source}
                Your browser does not support the video tag.
            </video>
        </div>

        <!-- 関連動画のコンテナ -->
        <aside class="related-videos-container">
"""

# HTMLのフッター部分
html_footer = """
        </aside>
    </div>
    <script src="script.js"></script> <!-- JavaScriptの読み込み -->
</body>
</html>
"""

# 関連動画リンクのテンプレート
template = """
            <a href="{video_path}" class="related-video">
                <img src="{img_path}" alt="Video {index}" class="thumbnail">
                <div class="video-info">
                    <div class="video-title">{video_title}</div>
                    <div class="video-channel">Channel Name {index}</div>
                </div>
            </a>
"""

# 出力用HTMLリスト
html_blocks = []

try:
    # ファイルの一覧を取得し、ナチュラルソートで並べ替え
    img_files = sorted((f for f in os.listdir(img_folder) if f.endswith(".png")), key=natural_sort_key)
    video_files = sorted((f for f in os.listdir(video_folder) if f.endswith(".mp4")), key=natural_sort_key)

    # imgとvideoファイルを順番にペアリング
    for index, (img_file, video_file) in enumerate(zip(img_files, video_files), start=1):
        raw_title = os.path.splitext(video_file)[0]  # .mp4を除いたファイル名
        clean_title = remove_index_prefix(raw_title)  # インデックス番号を削除
        truncated_title = truncate_title_by_tokens(clean_title)  # トークン数で長さ制限を適用
        html_blocks.append(template.format(
            video_path=f"video/{html.escape(video_file)}",
            img_path=f"img/{html.escape(img_file)}",
            video_title=html.escape(truncated_title),
            index=index
        ))

    # メイン動画プレイヤーの動画ソース
    if video_files:
        main_video_source = f'<source src="video/{html.escape(video_files[0])}" type="video/mp4">'
    else:
        main_video_source = '<p>No video available</p>'

    # 最終HTMLを結合
    final_html = html_header.format(main_video_source=main_video_source) + "\n".join(html_blocks) + html_footer

    # 出力するHTMLファイルに書き込み
    output_file = "output-2.html"
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(final_html)

    print(f"HTMLファイルが '{output_file}' に出力されました。")

except Exception as e:
    print(f"エラーが発生しました: {e}")
