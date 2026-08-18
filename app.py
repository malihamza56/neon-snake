import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Neon Snake", page_icon="🐍", layout="centered")

# Hide default streamlit chrome for a cleaner mobile look
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding-top: 1rem; padding-bottom: 0rem;}
    body {background-color: #05050a;}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h2 style='text-align:center; color:#C6FF3D; font-family:monospace;"
    "text-shadow:0 0 12px #C6FF3D;'>🐍 NEON SNAKE</h2>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center; color:#38FFE0; font-family:monospace;'>"
    "Swipe or tap the arrows to play</p>",
    unsafe_allow_html=True
)

game_html = """
<div style="display:flex; flex-direction:column; align-items:center; background:#05050a;">
  <canvas id="game" width="360" height="360"
    style="background:#0a0a10; border:3px solid #C6FF3D;
    border-radius:16px; box-shadow:0 0 20px #C6FF3D55; touch-action:none;">
  </canvas>

  <div id="score" style="color:#38FFE0; font-family:monospace; font-size:20px;
    margin-top:10px; text-shadow:0 0 8px #38FFE0;">SCORE: 0</div>

  <div id="controls" style="display:grid; grid-template-columns:60px 60px 60px;
    grid-template-rows:60px 60px 60px; gap:6px; margin-top:16px;">
    <div></div>
    <button onclick="setDir(0,-1)" class="ctrl">▲</button>
    <div></div>
    <button onclick="setDir(-1,0)" class="ctrl">◀</button>
    <div></div>
    <button onclick="setDir(1,0)" class="ctrl">▶</button>
    <div></div>
    <button onclick="setDir(0,1)" class="ctrl">▼</button>
    <div></div>
  </div>

  <button id="restart" onclick="resetGame()"
    style="margin-top:16px; padding:10px 24px; background:#FF27A8; color:white;
    border:none; border-radius:10px; font-family:monospace; font-weight:bold;
    box-shadow:0 0 12px #FF27A8AA;">RESTART</button>
</div>

<style>
  .ctrl {
    background:#12121a; color:#C6FF3D; border:2px solid #C6FF3D;
    border-radius:10px; font-size:22px; box-shadow:0 0 8px #C6FF3D66;
  }
  .ctrl:active { background:#C6FF3D; color:#05050a; }
</style>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const box = 18;
const cols = canvas.width / box;
const rows = canvas.height / box;

let snake, dir, food, score, gameOver, loopId;

function resetGame() {
  snake = [{x: 8, y: 8}, {x: 7, y: 8}, {x: 6, y: 8}];
  dir = {x: 1, y: 0};
  score = 0;
  gameOver = false;
  placeFood();
  document.getElementById("score").innerText = "SCORE: 0";
  if (loopId) clearInterval(loopId);
  loopId = setInterval(tick, 120);
}

function placeFood() {
  food = {
    x: Math.floor(Math.random() * cols),
    y: Math.floor(Math.random() * rows)
  };
}

function setDir(x, y) {
  if (dir.x === -x && dir.y === -y) return; // no reverse
  dir = {x, y};
}

document.addEventListener("keydown", (e) => {
  if (e.key === "ArrowUp") setDir(0, -1);
  else if (e.key === "ArrowDown") setDir(0, 1);
  else if (e.key === "ArrowLeft") setDir(-1, 0);
  else if (e.key === "ArrowRight") setDir(1, 0);
});

// swipe controls
let touchStartX = 0, touchStartY = 0;
canvas.addEventListener("touchstart", (e) => {
  touchStartX = e.touches[0].clientX;
  touchStartY = e.touches[0].clientY;
}, {passive: true});

canvas.addEventListener("touchend", (e) => {
  const dx = e.changedTouches[0].clientX - touchStartX;
  const dy = e.changedTouches[0].clientY - touchStartY;
  if (Math.abs(dx) > Math.abs(dy)) {
    setDir(dx > 0 ? 1 : -1, 0);
  } else {
    setDir(0, dy > 0 ? 1 : -1);
  }
}, {passive: true});

function tick() {
  if (gameOver) return;
  const head = {x: snake[0].x + dir.x, y: snake[0].y + dir.y};

  if (head.x < 0 || head.x >= cols || head.y < 0 || head.y >= rows ||
      snake.some(s => s.x === head.x && s.y === head.y)) {
    gameOver = true;
    clearInterval(loopId);
    draw();
    ctx.fillStyle = "#FF27A8";
    ctx.font = "bold 26px monospace";
    ctx.textAlign = "center";
    ctx.shadowColor = "#FF27A8";
    ctx.shadowBlur = 12;
    ctx.fillText("GAME OVER", canvas.width/2, canvas.height/2);
    return;
  }

  snake.unshift(head);
  if (head.x === food.x && head.y === food.y) {
    score++;
    document.getElementById("score").innerText = "SCORE: " + score;
    placeFood();
  } else {
    snake.pop();
  }
  draw();
}

function draw() {
  ctx.fillStyle = "#0a0a10";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // food
  ctx.fillStyle = "#FF27A8";
  ctx.shadowColor = "#FF27A8";
  ctx.shadowBlur = 10;
  ctx.fillRect(food.x*box, food.y*box, box-2, box-2);

  // snake
  snake.forEach((s, i) => {
    ctx.fillStyle = i === 0 ? "#FF27A8" : "#C6FF3D";
    ctx.shadowColor = i === 0 ? "#FF27A8" : "#C6FF3D";
    ctx.shadowBlur = 8;
    ctx.fillRect(s.x*box, s.y*box, box-2, box-2);
  });
  ctx.shadowBlur = 0;
}

resetGame();
</script>
"""

components.html(game_html, height=650, scrolling=False)

st.markdown(
    "<p style='text-align:center; color:#666; font-family:monospace; font-size:12px;'>"
    "Built with Python + Streamlit + HTML5 Canvas</p>",
    unsafe_allow_html=True
)