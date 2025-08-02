import cv2
import os
import re
import sys
import glob #img中身削除用

def natural_sort_key(s):
    """ナチュラルソートのためのキー関数"""
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

def sanitize_video_filenames(folder_path):
    """
    フォルダ内の動画ファイル名をリネームする関数
    例: "001_sample.mp4" -> "sample.mp4"
    """
    video_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.mp4')]
    sanitized_files = []

    for video_file in video_files:
        original_path = os.path.join(folder_path, video_file)

        # ファイル名の冒頭から数字とアンダーバーを削除
        new_name = re.sub(r'^[0-9_]+', '', video_file)
        new_path = os.path.join(folder_path, new_name)

        # ファイル名が変更されている場合のみリネーム
        if video_file != new_name:
            os.rename(original_path, new_path)
            print(f"Renamed: {original_path} -> {new_path}")
        else:
            print(f"No change: {original_path}")

        sanitized_files.append(new_name)

    return sanitized_files

def extract_frames_from_folder(input_folder, output_folder, timestamp):
    # ファイル名をリネームして取得
    video_files = sanitize_video_filenames(input_folder)
    video_files = sorted(video_files, key=natural_sort_key)

    os.makedirs(output_folder, exist_ok=True)
    frame_count = 1

    for video_file in video_files:
        video_path = os.path.join(input_folder, video_file)
        # タイムスタンプを秒に変換
        h, m, s = map(int, ("0:0:" + timestamp).split(":")[-3:])
        time_in_seconds = h * 3600 + m * 60 + s
        # 動画ファイルを開く
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"Error: Cannot open video file: {video_path}")
            continue
        # フレームレートを取得し、指定フレームに移動
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_number = int(time_in_seconds * fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        # フレームを取得
        success, frame = cap.read()
        if success:
            # フレームを保存
            frame_filename = f"{frame_count:04d}.png"
            frame_path = os.path.join(output_folder, frame_filename)
            cv2.imwrite(frame_path, frame)
            print(f"Frame saved: {frame_path}")
            frame_count += 1
        else:
            print(f"Error: Could not extract frame at {timestamp} from {video_file}")
        # リソースを解放
        cap.release()


# 動作確認用コード
if __name__ == "__main__":
    
    # バッチファイルからの引数を取得
    folder_name = sys.argv[1] if len(sys.argv) > 1 else "default_folder"
    frame_time = sys.argv[2] if len(sys.argv) > 2 else "default_time"

    # imgフォルダのパス
    img_dir = f"C:/Develop_trainning/{folder_name}/img"

    # フォルダパスをファイルパス化してすべて取得
    files = glob.glob(os.path.join(img_dir, "*"))

    # ファイルが存在する場合のみ削除
    if files:
        for file in files:
            try:
                os.remove(file)
                print(f"Deleted: {file}")
            except Exception as e:
                print(f"Error deleting {file}: {e}")
        print("All files deleted.")
    else:
        print("The folder is already empty.")

    # 入力フォルダと出力フォルダを指定
    input_dir = f"C:/Develop_trainning/{folder_name}/video"  # 動画ファイルが入ったフォルダ
    output_dir = f"C:/Develop_trainning/{folder_name}/img"  # フレーム画像の保存先フォルダ

    # 抽出を実行
    extract_frames_from_folder(input_dir, output_dir, timestamp=frame_time)
