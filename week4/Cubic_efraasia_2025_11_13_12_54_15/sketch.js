let port;
let reader;
let distance = 0;     

let history = [];
const HISTORY_LEN = 8;

let audioContextOn = false;
let fft;
let mic;
let oscillate, oscillate2;


function setup() {
  createCanvas(600, 400);
    let btn = createButton("Start Experience");
  btn.position(10, 10);
  btn.mousePressed(connectSerial);
  textAlign(CENTER);

  // 等用户点击再启动
  getAudioContext().suspend();

  // --- 麦克风输入 ---
  mic = new p5.AudioIn();

  // --- FFT 分析 ---
  fft = new p5.FFT();

  // --- 振荡器1 ---

  // if()
  oscillate = new p5.Oscillator("sine");
  oscillate.freq(200);
  oscillate.amp(0.2); // 初始音量较小，避免突兀

  // --- 振荡器2 ---
  oscillate2 = new p5.Oscillator("sawtooth");
  oscillate2.freq(400);
  oscillate2.amp(0.1);
}


async function connectSerial() {
  port = await navigator.serial.requestPort({});
  await port.open({ baudRate: 9600 });
  
  if (!audioContextOn) {
    userStartAudio();
    mic.start();

    // 启动振荡器
    oscillate.start();
    oscillate2.start();

    audioContextOn = true;
  }

  reader = port.readable.getReader();
  readLoop();
}

async function readLoop() {
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    if (!value) continue;

    buffer += decoder.decode(value);
    let lines = buffer.split("\n");
    buffer = lines.pop();

    for (let line of lines) {
      line = line.trim();
      if (line.length === 0) continue;

      let num = parseFloat(line);
      if (!isNaN(num)) {
        history.push(num);
        if (history.length > HISTORY_LEN) history.shift();

        let sum = 0;
        for (let v of history) sum += v;
        distance = sum / history.length;
      }
    }
  }
}

function draw() {
  background(255);
  fill(0);
  textSize(14);
  
  console.log(distance)

  if (audioContextOn) {
    // 获取麦克风实时音量（0.0 ~ 1.0）
    let level = mic.getLevel();

    // 用麦克风音量动态控制振荡器参数
    let freq1 = map(level, 0, 0.3, 150, 600, true);
    let freq2 = map(distance, 0, 10, 400, 900, true);

    oscillate.freq(freq1);
    oscillate2.freq(freq2);

    // 同时也让音量轻微变化
    oscillate.amp(map(distance, 0, 10, 0.1, 0.4, true),2);
    oscillate2.amp(map(level, 0, 0.3, 0.05, 0.3, true),2);

    // 将FFT输入设为“主输出混音”
    fft.setInput();

    // 获取波形数据
    let wave = fft.waveform();
    drawWaveForm(width * 0.25, height / 2, wave);

    // 绘制麦克风强度
    fill(255, 0, 0, 150);
    noStroke();
    let d = constrain(level * 800, 10, 200);
    ellipse(width * 0.75, height / 2, d, d);
    fill(0);
    text("Mic Amplitude", width * 0.75, height / 2 + 100);
  } else {
    text("Welcome", width / 2, height / 2);
  }
}


// 绘制波形
function drawWaveForm(ox, oy, wave) {
  let spacingX = (width * 0.5) / wave.length;
  let waveAmplitude = 120;

  push();
  translate(ox, oy);

  noFill();
  stroke(0);
  strokeWeight(1.5);
  beginShape();
  for (let i = 0; i < wave.length; i++) {
    let vX = spacingX * i;
    let vY = wave[i] * waveAmplitude;
    curveVertex(vX, vY);
  }
  endShape();

  pop();
}