window.addEventListener('DOMContentLoaded', () => {
  const videoPlayer = document.getElementById('myVideo');
  const volumeSlider = document.getElementById('volumeSlider');
  const volumeValue = document.getElementById('volumeValue');

  // 初期設定: 動画の音量を10%に設定
  videoPlayer.volume = 0.1;

  // スライダーの音量調整
  volumeSlider.addEventListener('input', (event) => {
      const volume = event.target.value;
      videoPlayer.volume = volume / 100;
      volumeValue.textContent = volume;
      tooltip.textContent = volume;
  });

  // スライダーにカーソルがあるときにツールチップを表示
  volumeSlider.addEventListener('mousemove', (event) => {
      const volume = event.target.value;
      tooltip.textContent = volume;

      // ツールチップの位置を調整
      const rect = volumeSlider.getBoundingClientRect();
      const sliderWidth = volumeSlider.offsetWidth;
      const offset = ((volume - volumeSlider.min) / (volumeSlider.max - volumeSlider.min)) * sliderWidth;
      
      tooltip.style.left = `${offset}px`;
      tooltip.style.opacity = 1;
  });

  // マウスがスライダーから離れたときにツールチップを非表示にする
  volumeSlider.addEventListener('mouseleave', () => {
      tooltip.style.opacity = 0;
  });
});



document.addEventListener('DOMContentLoaded', function() {
  // 全ての関連動画リンクを取得
  const relatedVideos = document.querySelectorAll('.related-video');

  relatedVideos.forEach(video => {
      video.addEventListener('click', function(event) {
          // デフォルトのリンク動作を無効にする
          event.preventDefault();

          // プレイヤーに新しいソースを設定
          const videoSrc = video.getAttribute('href');
          const videoPlayer = document.getElementById('myVideo');
          videoPlayer.src = videoSrc;

    
         // 動画を再生
          videoPlayer.play();
      });
  });
});

  