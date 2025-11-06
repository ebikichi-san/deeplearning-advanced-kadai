from django.shortcuts import render
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model
import numpy as np
import os

# ===== モデル読込（提出用ダミーファイル） =====
# 提出時は軽量ダミーファイルに置き換え
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'dummy_vgg16.h5')

# ダミーファイル読み込み
# 実際にはこのファイルの中身は空なので推論は行われません
try:
    model = load_model(MODEL_PATH)
except Exception as e:
    model = None  # 提出用なので実行時エラーを避けるため

# ===== メイン処理 =====
def index(request):
    return render(request, 'prediction/index.html')

def classify(request):
    context = {}

    if request.method == 'POST' and 'image' in request.FILES:
        uploaded_file = request.FILES['image']

        # 画像の保存先パス
        img_path = os.path.join(BASE_DIR, 'media', uploaded_file.name)

        # メディアフォルダがなければ作成
        os.makedirs(os.path.dirname(img_path), exist_ok=True)

        # ファイル保存
        with open(img_path, 'wb+') as destination:
            for chunk in uploaded_file.chunks():
                destination.write(chunk)

        try:
            # 画像読み込み＆前処理
            img = image.load_img(img_path, target_size=(224, 224))
            x = image.img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x = preprocess_input(x)

            # ダミーファイルのため推論はスキップ
            preds = []
            decoded = []

            context['filename'] = uploaded_file.name
            context['preds'] = decoded
            context['image_url'] = '/media/' + uploaded_file.name

        except Exception as e:
            context['error'] = f"エラーが発生しました: {str(e)}"

    return render(request, 'prediction/index.html', context)
