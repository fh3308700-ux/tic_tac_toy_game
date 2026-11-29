import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Tic Tac Toe Ultimate",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

GAME_HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Nunito:wght@500;600;700;800;900&display=swap');
:root {
  --bg:#08051b; --panel:#160b32; --panel2:#1e1042; --line:#a98aff;
  --pink:#ff27d5; --cyan:#22eaff; --gold:#ffd64a; --green:#49ffb0;
  --text:#fff; --muted:#c8b7f4; --grid:#aa8aff;
}
*{box-sizing:border-box}
body{margin:0;background:transparent;color:var(--text);font-family:'Nunito',sans-serif}
.app{
  min-height:690px;padding:18px 20px 22px;border-radius:20px;overflow:hidden;
  background:
    radial-gradient(ellipse at 50% 45%,rgba(106,35,202,.32),transparent 48%),
    radial-gradient(ellipse at 95% 85%,rgba(0,220,255,.18),transparent 35%),
    linear-gradient(135deg,#17072d,#09071c 70%);
  border:2px solid rgba(50,255,223,.55);
  box-shadow:0 0 25px rgba(0,255,220,.2),inset 0 0 45px rgba(255,0,200,.08);
}
.layout{display:grid;grid-template-columns:270px minmax(300px,1fr) 270px;gap:22px;align-items:center;max-width:1450px;margin:auto}
.left,.right{display:flex;flex-direction:column;gap:13px;min-width:0}
.logo{text-align:center;font-family:'Baloo 2';font-size:34px;line-height:1.05;font-weight:800;color:#fff;text-shadow:0 0 9px var(--pink),0 0 22px var(--pink)}
.logo span{display:block;font-size:15px;letter-spacing:6px;color:var(--cyan);margin-top:2px;text-shadow:0 0 10px var(--cyan)}
.quick{display:flex;gap:10px;justify-content:space-between}
.smallbtn,.action,.mode,.seg button,.morebtn{
  cursor:pointer;border:1px solid rgba(255,255,255,.18);color:white;background:#170a30;
  border-radius:14px;font-family:'Nunito';font-weight:900;transition:.15s;
}
.smallbtn{height:48px;flex:1;font-size:20px;box-shadow:0 4px 0 #09051a}
.smallbtn:hover,.action:hover,.mode:hover,.seg button:hover,.morebtn:hover{filter:brightness(1.22);transform:translateY(-2px)}
.action{height:54px;font-size:19px;border:2px solid var(--gold);box-shadow:0 0 12px #ffce4c55}
.player{
  border:2px solid rgba(255,255,255,.18);border-radius:20px;padding:12px 14px;
  display:flex;align-items:center;justify-content:space-between;background:#100923cc;min-height:82px;
}
.player.active.x{border-color:var(--pink);box-shadow:0 0 18px #ff27d577}
.player.active.o{border-color:var(--cyan);box-shadow:0 0 18px #22eaff77}
.playername{font-size:20px;font-weight:900;display:flex;align-items:center;gap:9px}
.symbol{font-size:48px;line-height:1;font-weight:900}
.xcolor{color:var(--pink);text-shadow:0 0 12px var(--pink)}
.ocolor{color:var(--cyan);text-shadow:0 0 12px var(--cyan)}
.score{font-family:'Baloo 2';font-size:40px;font-weight:900}
.draws{text-align:center;color:var(--muted);font-weight:900;font-size:18px}
.message{font-family:'Baloo 2';font-size:30px;line-height:1.1;text-align:center;color:white;text-shadow:0 0 12px var(--pink);min-height:40px}
.actionrow{display:flex;gap:9px}
.actionrow .action{flex:1;font-size:17px}
.action.undo{border-color:#9b78ff}
.center{min-width:0}
.board-shell{
  position:relative;width:100%;max-width:680px;margin:auto;aspect-ratio:1;
  padding:16px;border-radius:38px;border:3px solid #6745b8;
  background:rgba(24,10,53,.88);box-shadow:0 0 30px #7b4dff33,inset 0 0 28px #9a61ff18;
}
.board{
  width:100%;height:100%;display:grid;gap:0;position:relative;z-index:1;
  touch-action:manipulation;
}
.cell{
  min-width:0;min-height:0;border:0;border-radius:0;background:transparent;cursor:pointer;
  color:white;font-family:'Baloo 2';font-size:clamp(27px,5.4vw,68px);font-weight:900;
  display:flex;align-items:center;justify-content:center;padding:0;position:relative;
  text-shadow:0 0 12px currentColor;transition:background .12s,transform .12s;
}
.cell:hover:empty{background:#a77aff17}
.cell.x{color:var(--pink);animation:pop .18s ease-out}
.cell.o{color:var(--cyan);animation:pop .18s ease-out}
.cell:disabled{cursor:default}
@keyframes pop{from{transform:scale(.55)}to{transform:scale(1)}}
.gridline{position:absolute;background:var(--grid);border-radius:8px;z-index:2;pointer-events:none;box-shadow:0 0 7px var(--grid),0 0 16px #9a68ff88}
.win-svg{position:absolute;inset:0;width:100%;height:100%;z-index:5;pointer-events:none;overflow:visible}
.win-svg line{stroke:#fff36b;stroke-width:1.25;stroke-linecap:round;filter:drop-shadow(0 0 1px #fff) drop-shadow(0 0 2.6px #ffcb28);stroke-dasharray:1;stroke-dashoffset:1;animation:draw .45s ease forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.label{font-size:14px;font-weight:1000;letter-spacing:1.2px;color:#bba8f5;margin:3px 3px -5px}
.mode{height:61px;font-size:24px;color:#d9cbff;border:2px solid #45325f;background:#100824}
.mode.selected{background:linear-gradient(135deg,#ff32d6,#8e20ff);border-color:#ff9cf0;color:white;box-shadow:0 0 15px #ff27d577}
.mode.new:after{content:'NEW';font-size:10px;color:#1a1030;background:#ffe34f;padding:2px 7px;border-radius:8px;position:absolute;margin:-20px 0 0 6px}
.morebtn{height:52px;font-size:18px;border:2px solid #a77cff}
.seg{display:flex;background:#100824;border:2px solid #38245a;border-radius:17px;padding:4px;gap:3px}
.seg button{flex:1;padding:10px 4px;font-size:15px;border:0;background:transparent;color:#d4c7f8;border-radius:12px}
.seg button.selected{background:linear-gradient(135deg,#27eaff,#21b9ee);color:#07152b;box-shadow:0 0 12px #22eaff77}
.seg.level button.selected{background:linear-gradient(135deg,#c7ff4a,#35ffb0);color:#09231b}
.hintbox{font-size:13px;color:#d3c6fa;text-align:center;min-height:18px}
.overlay{
  position:fixed;inset:0;z-index:20;background:#080416bb;display:none;align-items:center;justify-content:center;padding:20px;
}
.modal{width:min(420px,95vw);padding:25px;border-radius:25px;text-align:center;background:linear-gradient(145deg,#27104b,#100923);border:2px solid var(--pink);box-shadow:0 0 35px #ff27d577}
.modal h2{font-family:'Baloo 2';font-size:34px;margin:0 0 5px}
.modal p{color:#d9cffa;font-size:16px}
.modalrow{display:flex;gap:10px;margin-top:18px}
.modalrow button{flex:1;padding:13px 8px;font-size:17px}
.primary{background:linear-gradient(135deg,#ff35d7,#922bff);border:0}
.secondary{background:#20133d;border:1px solid #a58aff}
.hidden{display:none!important}
.toast{color:var(--gold);text-align:center;min-height:20px;font-size:13px}
@media(max-width:1050px){
 .layout{grid-template-columns:220px minmax(280px,1fr);gap:16px}
 .right{grid-column:1 / -1;display:grid;grid-template-columns:repeat(3,1fr);align-items:start}
 .right .label{grid-column:1/-1}
}
@media(max-width:680px){
 .app{padding:12px}
 .layout{grid-template-columns:1fr;gap:14px}
 .center{grid-row:1}
 .left{grid-row:2}
 .right{grid-row:3;display:flex}
 .board-shell{max-width: min(92vw,540px);padding:10px;border-radius:23px}
 .logo{font-size:29px}
 .symbol{font-size:38px}
 .message{font-size:25px}
 .mode{height:49px;font-size:19px}
}
</style>
</head>
<body>
<div class="app">
 <div class="layout">
  <section class="left">
   <div class="logo">TIC TAC TOE<span>U L T I M A T E</span></div>
   <div class="quick">
    <button class="smallbtn" id="statsBtn" title="Statistics">▮</button>
    <button class="smallbtn" id="soundBtn" title="Sound">🔊</button>
    <button class="smallbtn" id="styleBtn" title="Change style">🎨</button>
    <button class="smallbtn" id="langBtn" title="Language">🇺🇸</button>
   </div>
   <button class="action" id="styleAction">🎨 &nbsp; Style: Neon</button>
   <div class="player active x" id="playerX">
    <div class="playername"><span class="symbol xcolor">×</span><span>You <small>⇄</small></span></div><div class="score xcolor" id="scoreX">0</div>
   </div>
   <div class="draws">Draws&nbsp; <b id="scoreD">0</b></div>
   <div class="player" id="playerO">
    <div class="playername"><span class="symbol ocolor">○</span><span id="opponentName">Bot</span></div><div class="score ocolor" id="scoreO">0</div>
   </div>
   <div class="message" id="message">Tap a square!</div>
   <div class="actionrow">
    <button class="action" id="hintBtn">💡 Hint</button>
    <button class="action undo" id="undoBtn">↶ Undo</button>
   </div>
   <div class="hintbox" id="hintText"></div>
   <button class="action" id="restartBtn">↻ Restart Game</button>
  </section>

  <section class="center">
   <div class="board-shell" id="boardShell">
    <div class="board" id="board"></div>
    <svg class="win-svg" id="winSvg" viewBox="0 0 100 100" preserveAspectRatio="none"></svg>
   </div>
  </section>

  <section class="right">
   <div class="label">MODE</div>
   <button class="mode selected" data-size="3">Classic</button>
   <button class="mode new" data-size="4">Infinity</button>
   <button class="mode" data-size="5">5×5</button>
   <button class="mode" data-size="6">6×6</button>
   <button class="morebtn" id="moreBtn">More⌄</button>
   <div id="moreModes" class="hidden">
    <button class="mode" data-size="7">7×7</button>
    <button class="mode" data-size="8">8×8</button>
   </div>
   <div class="label">PLAY AGAINST</div>
   <div class="seg" id="opponentSeg">
    <button class="selected" data-opponent="bot">▣ vs Bot</button>
    <button data-opponent="human">♟ 2 Players</button>
   </div>
   <div class="label">LEVEL</div>
   <div class="seg level" id="levelSeg">
    <button class="selected" data-level="easy">Easy</button>
    <button data-level="medium">Medium</button>
    <button data-level="hard">Hard</button>
   </div>
   <div class="label">GAME INFO</div>
   <div class="hintbox" id="info">Classic: connect 3 in a row.</div>
  </section>
 </div>
</div>

<div class="overlay" id="resultOverlay">
 <div class="modal">
  <h2 id="resultTitle">🏆 You Win!</h2>
  <p id="resultDesc">Great move!</p>
  <div class="modalrow">
   <button class="action primary" id="playAgain">▶ Play Again</button>
   <button class="action secondary" id="closeModal">✕ Close</button>
  </div>
 </div>
</div>
<div class="overlay" id="statsOverlay">
 <div class="modal">
  <h2>📊 Statistics</h2>
  <p id="statsText"></p>
  <div class="modalrow"><button class="action primary" id="closeStats">Close</button></div>
 </div>
</div>

<script>
(() => {
 const $ = id => document.getElementById(id);
 let size=3, winLength=3, board=[], current='X', gameOver=false, opponent='bot', level='easy';
 let scores={X:0,O:0,D:0}, history=[], soundOn=true, styleIndex=0, language=0, winningCombo=null;
 const styles=[
  {name:'Neon',bg:'#08051b',panel:'#160b32',pink:'#ff27d5',cyan:'#22eaff',grid:'#aa8aff'},
  {name:'Ocean',bg:'#031a2b',panel:'#07304a',pink:'#42d9ff',cyan:'#49ffb0',grid:'#48cfff'},
  {name:'Sunset',bg:'#260b20',panel:'#40152e',pink:'#ff8a3d',cyan:'#ff4eb8',grid:'#ffad66'},
  {name:'Emerald',bg:'#061d19',panel:'#0c352c',pink:'#6bffb2',cyan:'#36e0d0',grid:'#68ffc2'}
 ];
 let audioCtx=null;
 function beep(freq=520,duration=.07){
  if(!soundOn)return;
  try{audioCtx ||= new (window.AudioContext||window.webkitAudioContext)();let o=audioCtx.createOscillator(),g=audioCtx.createGain();o.connect(g);g.connect(audioCtx.destination);o.frequency.value=freq;g.gain.value=.035;o.start();o.stop(audioCtx.currentTime+duration)}catch(e){}
 }
 function setStyle(){
  const s=styles[styleIndex],r=document.documentElement;
  r.style.setProperty('--bg',s.bg);r.style.setProperty('--panel',s.panel);r.style.setProperty('--pink',s.pink);r.style.setProperty('--cyan',s.cyan);r.style.setProperty('--grid',s.grid);
  $('styleAction').textContent='🎨  Style: '+s.name;
 }
 function render(){
  const el=$('board');el.innerHTML='';el.style.gridTemplateColumns=`repeat(${size},1fr)`;el.style.gridTemplateRows=`repeat(${size},1fr)`;
  const gap=size>=6?5:8;el.style.gap=gap+'px';
  for(let i=0;i<board.length;i++){
   const b=document.createElement('button');b.className='cell'+(board[i]?' '+board[i].toLowerCase():'');
   b.textContent=board[i]||'';b.setAttribute('aria-label',`row ${Math.floor(i/size)+1}, column ${i%size+1}`);
   b.disabled=gameOver||!!board[i];b.addEventListener('click',()=>move(i));el.appendChild(b);
  }
  // Draw strong grid separators as actual overlay elements, independent of button layout.
  el.querySelectorAll('.gridline').forEach(x=>x.remove());
  for(let i=1;i<size;i++){
   const v=document.createElement('div');v.className='gridline';v.style.width='3px';v.style.top='0';v.style.bottom='0';v.style.left=`calc(${i*100/size}% - 1.5px)`;el.appendChild(v);
   const h=document.createElement('div');h.className='gridline';h.style.height='3px';h.style.left='0';h.style.right='0';h.style.top=`calc(${i*100/size}% - 1.5px)`;el.appendChild(h);
  }
  drawWinningLine();
  $('scoreX').textContent=scores.X;$('scoreO').textContent=scores.O;$('scoreD').textContent=scores.D;
  $('playerX').classList.toggle('active',current==='X'&&!gameOver);
  $('playerO').classList.toggle('active',current==='O'&&!gameOver);
  $('playerX').classList.toggle('x',true);$('playerO').classList.toggle('o',true);
  $('opponentName').textContent=opponent==='bot'?'Bot':'Player O';
  $('message').textContent=gameOver?(winningCombo?(current==='X'?'You won!':'Player O wins!'):'It’s a draw!'):(current==='X'?'Tap a square!':(opponent==='bot'?'Bot is thinking…':'Player O’s turn'));
 }
 function findWin(p){
  const dirs=[[0,1],[1,0],[1,1],[1,-1]];
  for(let r=0;r<size;r++)for(let c=0;c<size;c++){
   const start=r*size+c;if(board[start]!==p)continue;
   for(const [dr,dc] of dirs){
    const cells=[];for(let k=0;k<winLength;k++){let rr=r+dr*k,cc=c+dc*k;if(rr<0||rr>=size||cc<0||cc>=size||board[rr*size+cc]!==p)break;cells.push(rr*size+cc)}
    if(cells.length===winLength)return cells;
   }
  }return null;
 }
 function drawWinningLine(){
  const svg=$('winSvg');svg.innerHTML='';if(!winningCombo)return;
  const first=winningCombo[0],last=winningCombo[winningCombo.length-1];
  const x1=(first%size+.5)*100/size,y1=(Math.floor(first/size)+.5)*100/size;
  const x2=(last%size+.5)*100/size,y2=(Math.floor(last/size)+.5)*100/size;
  // SVG is positioned over the board shell. Extend slightly beyond endpoint cells.
  const dx=x2-x1,dy=y2-y1,len=Math.hypot(dx,dy),ux=dx/len,uy=dy/len,extension=5.5;
  const line=document.createElementNS('http://www.w3.org/2000/svg','line');
  line.setAttribute('x1',x1-ux*extension);line.setAttribute('y1',y1-uy*extension);
  line.setAttribute('x2',x2+ux*extension);line.setAttribute('y2',y2+uy*extension);
  svg.appendChild(line);
 }
 function finish(p,combo){
  gameOver=true;winningCombo=combo;current=p||current;
  if(p)scores[p]++;else scores.D++;
  render();$('resultTitle').textContent=p?(p==='X'?'🏆 You Win!':'🏆 '+(opponent==='bot'?'Bot':'Player O')+' Wins!'):'🤝 It’s a Draw!';
  $('resultDesc').textContent=p?'The winning line highlights your winning combination.':'Great game! Try another round.';
  $('resultOverlay').style.display='flex';beep(p?780:330,.18);
 }
 function move(index,fromBot=false){
  if(gameOver||board[index])return;
  history.push({board:board.slice(),current,gameOver,winningCombo});
  board[index]=current;beep(current==='X'?570:680);
  const combo=findWin(current);if(combo){finish(current,combo);return}
  if(board.every(Boolean)){finish(null,null);return}
  current=current==='X'?'O':'X';render();
  if(opponent==='bot'&&current==='O'&&!gameOver)setTimeout(botMove,level==='hard'?180:260);
 }
 function botMove(){
  if(gameOver||current!=='O')return;
  let choice;
  const empty=board.map((v,i)=>v?null:i).filter(v=>v!==null);
  if(level!=='easy'){
   choice=findImmediate('O')??findImmediate('X');
  }
  if(choice===undefined||choice===null){
   if(level==='hard'&&size===3)choice=minimaxChoice();
   else choice=empty[Math.floor(Math.random()*empty.length)];
  }
  if(choice!==undefined)move(choice,true);
 }
 function findImmediate(p){
  for(let i=0;i<board.length;i++)if(!board[i]){board[i]=p;let win=findWin(p);board[i]='';if(win)return i}return null;
 }
 function minimaxChoice(){
  // Classic 3x3 hard mode: prioritize center, corners, then remaining squares.
  if(!board[4])return 4;
  const corners=[0,2,6,8].filter(i=>!board[i]);if(corners.length)return corners[Math.floor(Math.random()*corners.length)];
  const sides=[1,3,5,7].filter(i=>!board[i]);if(sides.length)return sides[0];
  return board.findIndex(v=>!v);
 }
 function resetRound(){
  board=Array(size*size).fill('');current='X';gameOver=false;winningCombo=null;history=[];$('hintText').textContent='';$('resultOverlay').style.display='none';render();
 }
 function undo(){
  if(!history.length||gameOver)return;
  let steps=(opponent==='bot'&&history.length>=2)?2:1;
  let prev;while(steps--&&history.length)prev=history.pop();
  if(prev){board=prev.board;current=prev.current;gameOver=false;winningCombo=null;render();$('hintText').textContent='Last move undone.';beep(400)}
 }
 function hint(){
  if(gameOver)return;
  let pick=findImmediate(current);
  if(pick===null)pick=findImmediate(current==='X'?'O':'X');
  if(pick===null||pick===undefined)pick=board.findIndex(v=>!v);
  $('hintText').textContent=pick>=0?`Try row ${Math.floor(pick/size)+1}, column ${pick%size+1}.`:'No moves available.';
  if(pick>=0){const cell=$('board').children[pick];cell.style.outline='3px solid var(--gold)';setTimeout(()=>cell.style.outline='',1100)}
 }
 function setSize(n){
  size=n;winLength=n;
  document.querySelectorAll('[data-size]').forEach(b=>b.classList.toggle('selected',Number(b.dataset.size)===n));
  $('info').textContent=`${n}×${n}: fill the entire row, column, or diagonal (${winLength} symbols) to win.`;
  resetRound();
 }
 document.querySelectorAll('[data-size]').forEach(b=>b.addEventListener('click',()=>setSize(Number(b.dataset.size))));
 $('moreBtn').onclick=()=>{$('moreModes').classList.toggle('hidden');$('moreBtn').textContent=$('moreModes').classList.contains('hidden')?'More⌄':'Less⌃'};
 document.querySelectorAll('[data-opponent]').forEach(b=>b.onclick=()=>{opponent=b.dataset.opponent;document.querySelectorAll('[data-opponent]').forEach(x=>x.classList.toggle('selected',x===b));resetRound()});
 document.querySelectorAll('[data-level]').forEach(b=>b.onclick=()=>{level=b.dataset.level;document.querySelectorAll('[data-level]').forEach(x=>x.classList.toggle('selected',x===b))});
 $('restartBtn').onclick=resetRound;$('playAgain').onclick=resetRound;$('undoBtn').onclick=undo;$('hintBtn').onclick=hint;
 $('closeModal').onclick=()=>{$('resultOverlay').style.display='none'};
 $('soundBtn').onclick=()=>{soundOn=!soundOn;$('soundBtn').textContent=soundOn?'🔊':'🔇';beep(500)};
 $('styleBtn').onclick=$('styleAction').onclick=()=>{styleIndex=(styleIndex+1)%styles.length;setStyle()};
 $('langBtn').onclick=()=>{language=(language+1)%2;$('langBtn').textContent=language?'🇵🇰':'🇺🇸';$('info').textContent=language?'Language option: Urdu selected (interface labels remain English).':'Classic: connect 3 in a row.'};
 $('statsBtn').onclick=()=>{$('statsText').textContent=`Player X wins: ${scores.X} · ${opponent==='bot'?'Bot':'Player O'} wins: ${scores.O} · Draws: ${scores.D}`;$('statsOverlay').style.display='flex'};
 $('closeStats').onclick=()=>{$('statsOverlay').style.display='none'};
 setStyle();render();
})();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=850, scrolling=True)
