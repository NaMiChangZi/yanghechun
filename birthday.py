import streamlit as st
from streamlit.components.v1 import html
st.set_page_config(page_title="🎂 生日惊喜", layout="wide")
html("""<div id="app" style="position:relative; width:100%; height:650px; overflow:hidden; background: #1a0f0a;">

    <!-- ========= 舞台（幕后内容，幕布拉开后显示） ========= -->
    <div id="stage" style="position:absolute; top:0; left:0; width:100%; height:100%; background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 50%, #fddb92 100%); overflow:hidden; z-index:1;">
        
        <!-- 1. 背景装饰：漂浮的云朵（纯CSS） -->
        <div style="position:absolute; top:10%; left:-10%; font-size:80px; opacity:0.6; animation: floatCloud 8s ease-in-out infinite; filter: drop-shadow(0 10px 20px rgba(255,255,255,0.3));">☁️</div>
        <div style="position:absolute; top:20%; right:-5%; font-size:100px; opacity:0.5; animation: floatCloud 10s ease-in-out infinite reverse; filter: drop-shadow(0 10px 20px rgba(255,255,255,0.3));">☁️</div>
        <div style="position:absolute; bottom:30%; left:15%; font-size:60px; opacity:0.4; animation: floatCloud 12s ease-in-out infinite 2s;">☁️</div>

        <!-- 2. 背景装饰：闪烁的小星星 -->
        <div style="position:absolute; top:5%; left:20%; font-size:24px; animation: twinkle 1.5s ease-in-out infinite;">✨</div>
        <div style="position:absolute; top:15%; right:25%; font-size:30px; animation: twinkle 2s ease-in-out infinite 0.5s;">⭐</div>
        <div style="position:absolute; bottom:40%; left:35%; font-size:20px; animation: twinkle 1.8s ease-in-out infinite 1s;">✨</div>
        <div style="position:absolute; top:45%; right:10%; font-size:28px; animation: twinkle 2.2s ease-in-out infinite 0.3s;">🌟</div>
        <div style="position:absolute; bottom:15%; left:5%; font-size:22px; animation: twinkle 1.6s ease-in-out infinite 0.8s;">✨</div>

        <!-- 3. 背景装饰：彩色波点（用径向渐变模拟） -->
        <div style="position:absolute; top:0; left:0; width:100%; height:100%; background-image: radial-gradient(circle at 20% 30%, rgba(255,255,255,0.3) 4px, transparent 4px), radial-gradient(circle at 80% 70%, rgba(255,255,255,0.2) 6px, transparent 6px), radial-gradient(circle at 40% 80%, rgba(255,255,255,0.25) 5px, transparent 5px); background-size: 100px 100px, 150px 150px, 80px 80px; pointer-events:none;"></div>

        <!-- 4. 顶部标题“生日快乐” -->
        <div style="position:absolute; top:15px; left:0; width:100%; text-align:center; font-size:42px; font-weight:900; color: #fff; text-shadow: 0 4px 20px rgba(255, 80, 120, 0.8), 0 0 40px rgba(255, 200, 0, 0.5); letter-spacing: 4px; z-index:10; font-family: 'Comic Sans MS', cursive, sans-serif;">
            🎂 生日快乐！🎂
        </div>

        <!-- 5. 你的主角：猫（上下浮动+呼吸） -->
        <img id="cat" src="你的猫咪图片路径/birthday_cat.png" style="position:absolute; bottom:22%; left:50%; transform:translateX(-50%); width:200px; cursor:pointer; animation: floatAndBreathe 3s ease-in-out infinite; z-index:20; filter: drop-shadow(0 10px 30px rgba(255, 100, 100, 0.3));" alt="生日猫">

        <!-- 6. 点击猫咪提示 -->
        <div style="position:absolute; bottom:8%; left:50%; transform:translateX(-50%); color:#fff; background:rgba(255, 80, 120, 0.8); padding:10px 30px; border-radius:50px; font-size:20px; font-weight:bold; box-shadow: 0 4px 20px rgba(255,0,0,0.3); backdrop-filter: blur(4px); border: 2px solid rgba(255,255,255,0.5); z-index:15; white-space:nowrap;">
            🎵 点击小猫开始献唱
        </div>

        <!-- 7. 音乐播放器 -->
        <audio id="audio-player" src="your_reality.mp3" preload="auto" loop></audio>

        <!-- 8. Emoji 降落雨（由JS生成） -->
        <div id="emoji-rain" style="position:absolute; top:0; left:0; width:100%; height:100%; pointer-events:none; overflow:hidden; z-index:5;"></div>
    </div>

    <!-- ========= 红色幕布（左右两扇，遮挡舞台） ========= -->
    <div id="curtain-left" style="position:absolute; top:0; left:0; width:50%; height:100%; background: #8B0000; background-image: repeating-linear-gradient(45deg, #a00000 0px, #a00000 3px, #7a0000 3px, #7a0000 8px); box-shadow: 4px 0 30px rgba(0,0,0,0.8); transition: transform 1.3s cubic-bezier(0.68, -0.55, 0.27, 1.55); transform: translateX(0); z-index:100; border-right: 3px solid #ffd700;"></div>
    <div id="curtain-right" style="position:absolute; top:0; right:0; width:50%; height:100%; background: #8B0000; background-image: repeating-linear-gradient(-45deg, #a00000 0px, #a00000 3px, #7a0000 3px, #7a0000 8px); box-shadow: -4px 0 30px rgba(0,0,0,0.8); transition: transform 1.3s cubic-bezier(0.68, -0.55, 0.27, 1.55); transform: translateX(0); z-index:100; border-left: 3px solid #ffd700;"></div>

    <!-- 幕布顶部金色装饰条 -->
    <div style="position:absolute; top:0; left:0; width:100%; height:12px; background: linear-gradient(90deg, #b8860b, #ffd700, #b8860b); z-index:101; box-shadow: 0 4px 10px rgba(0,0,0,0.5);"></div>

    <!-- ========= 右侧控制按钮（固定在右侧） ========= -->
    <div style="position:absolute; top:50%; right:25px; transform:translateY(-50%); z-index:200;">
        <button id="toggle-btn" style="font-size:22px; padding:20px 28px; background: linear-gradient(135deg, #ff416c, #ff4b2b); color:white; border:none; border-radius:60px; cursor:pointer; box-shadow: 0 8px 35px rgba(255, 50, 50, 0.6); font-weight:bold; display:flex; flex-direction:column; align-items:center; line-height:1.4; transition: all 0.2s; border: 3px solid #fff;">
            <span>🎂 生日</span>
            <span style="font-size:38px; margin-top:5px; animation: arrowBounce 1s ease-in-out infinite;">▶</span>
        </button>
        <div style="color:#fff; text-align:center; margin-top:15px; font-size:16px; background:rgba(0,0,0,0.6); padding:6px 18px; border-radius:30px; backdrop-filter: blur(4px); border: 1px solid rgba(255,255,255,0.3);">
            点击拉幕
        </div>
    </div>
</div>

<!-- ========= 样式表 ========= -->
<style>
    /* 猫咪浮动+呼吸 */
    @keyframes floatAndBreathe {
        0% { transform: translateX(-50%) translateY(0px) scale(1); }
        50% { transform: translateX(-50%) translateY(-18px) scale(1.06); }
        100% { transform: translateX(-50%) translateY(0px) scale(1); }
    }
    /* 云朵横向漂浮 */
    @keyframes floatCloud {
        0% { transform: translateX(0px); }
        50% { transform: translateX(60px); }
        100% { transform: translateX(0px); }
    }
    /* 星星闪烁 */
    @keyframes twinkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.2); }
    }
    /* 按钮箭头脉动 */
    @keyframes arrowBounce {
        0%, 100% { transform: translateX(0); }
        50% { transform: translateX(8px); }
    }
    /* Emoji 降落 */
    .emoji { 
        position: absolute; 
        font-size: 2.8rem; 
        animation: fall linear infinite; 
        pointer-events: none; 
        filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));
    }
    @keyframes fall {
        0% { top: -10%; opacity: 1; transform: rotate(0deg) scale(0.8); }
        100% { top: 110%; opacity: 0; transform: rotate(720deg) scale(1.2); }
    }
</style>

<!-- ========= JavaScript交互 ========= -->
<script>
    // 1. 生成降落 Emoji（蛋糕、礼物、彩带等）
    (function() {
        const container = document.getElementById('emoji-rain');
        const emojis = ['🎂', '🎉', '🎁', '🍰', '✨', '🥳', '🧁', '🎊', '💖', '🌸'];
        for (let i = 0; i < 50; i++) {
            let span = document.createElement('span');
            span.className = 'emoji';
            span.textContent = emojis[Math.floor(Math.random() * emojis.length)];
            span.style.left = Math.random() * 100 + '%';
            span.style.fontSize = (Math.random() * 1.8 + 1.8) + 'rem';
            span.style.animationDuration = (Math.random() * 4 + 5) + 's';
            span.style.animationDelay = (Math.random() * 8) + 's';
            container.appendChild(span);
        }
    })();

    // 2. 幕布开合控制
    const left = document.getElementById('curtain-left');
    const right = document.getElementById('curtain-right');
    const btn = document.getElementById('toggle-btn');
    let isOpen = false;

    btn.addEventListener('click', function() {
        isOpen = !isOpen;
        if (isOpen) {
            // 拉开
            left.style.transform = 'translateX(-100%)';
            right.style.transform = 'translateX(100%)';
            btn.innerHTML = '<span>🎂 生日</span><span style="font-size:38px; margin-top:5px; animation: arrowBounce 1s ease-in-out infinite;">◀</span>';
            btn.style.background = 'linear-gradient(135deg, #43e97b, #38f9d7)'; // 闭合时变绿色提示
        } else {
            // 闭合
            left.style.transform = 'translateX(0)';
            right.style.transform = 'translateX(0)';
            btn.innerHTML = '<span>🎂 生日</span><span style="font-size:38px; margin-top:5px; animation: arrowBounce 1s ease-in-out infinite;">▶</span>';
            btn.style.background = 'linear-gradient(135deg, #ff416c, #ff4b2b)';
        }
    });

    // 3. 点击猫咪播放音乐（且循环播放）
    const cat = document.getElementById('cat');
    const audio = document.getElementById('audio-player');
    cat.addEventListener('click', function() {
        if (audio.paused) {
            audio.play().catch(e => console.log('请先与页面交互再播放'));
        } else {
            audio.pause();
        }
    });

    // 为了兼容自动播放策略，也可以做一个全局点击激活（可选）
    document.addEventListener('click', function() {
        // 空点击激活音频上下文（某些浏览器需要）
    }, { once: true });
</script>""", height=650)
