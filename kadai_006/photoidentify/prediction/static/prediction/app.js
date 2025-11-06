// 1) アップロード画像プレビュー
// 2) 判定対象画像の表示（上はDjango側で表示）
// 3) 新規アップロード時に前回の判定結果クリア（= 画面遷移前にプレビューだけに戻す）

document.addEventListener('DOMContentLoaded', () => {
  const input = document.getElementById('imageInput');
  const previewArea = document.getElementById('previewArea');
  const previewImg = document.getElementById('previewImg');
  const predictBtn = document.getElementById('predictBtn');
  const clearBtn = document.getElementById('clearBtn');
  const form = document.getElementById('uploadForm');

  if (!input) return;

  input.addEventListener('change', () => {
    const file = input.files && input.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = e => {
        previewImg.src = e.target.result;
        previewArea.style.display = 'block';
        predictBtn.disabled = false;
        clearBtn.style.display = 'inline-block';
      }
      reader.readAsDataURL(file);
    } else {
      previewImg.src = '';
      previewArea.style.display = 'none';
      predictBtn.disabled = true;
      clearBtn.style.display = 'none';
    }
  });

  clearBtn?.addEventListener('click', () => {
    input.value = '';
    previewImg.src = '';
    previewArea.style.display = 'none';
    predictBtn.disabled = true;
    clearBtn.style.display = 'none';
    // 画面上の過去結果はサーバー再描画が必要なので、ここではプレビューだけクリア
  });
});
