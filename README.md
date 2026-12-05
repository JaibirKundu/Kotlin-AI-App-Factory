(function install2526EdgeLightAndTechEngine() {
  // 1. Edge-to-Edge Chasing & Breathing Neon Light (चस-बुझ और किनारों पर दौड़ती लाइट)
  const st = document.createElement("style");
  st.textContent = `
    @keyframes edgeRun { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
    @keyframes edgePulse { 0%,100%{box-shadow:0 0 18px #00f0ff, inset 0 0 14px #7b2cbf} 50%{box-shadow:0 0 34px #10b981, inset 0 0 22px #00f0ff} }
    @keyframes spinAura { 0%{transform:rotate(0deg)} 100%{transform:rotate(360deg)} }
    .edge-light-frame {
      position:fixed; inset:0; pointer-events:none; z-index:9999;
      border:3px solid transparent; border-radius:16px;
      background:linear-gradient(90deg,#00f0ff,#7b2cbf,#10b981,#f59e0b,#00f0ff) border-box;
      background-size:300% 300%;
      -webkit-mask:linear-gradient(#fff 0 0) padding-box, linear-gradient(#fff 0 0);
      -webkit-mask-composite:xor; mask-composite:exclude;
      animation:edgeRun 3s linear infinite, edgePulse 1.8s ease-in-out infinite;
    }
    .btn-spin-glow {
      position:relative; overflow:hidden;
      box-shadow:0 0 25px #00f0ff, 0 0 45px #7b2cbf !important;
      animation:edgePulse 0.7s linear infinite !important;
    }
    .btn-spin-glow::after {
      content:""; position:absolute; inset:-40%;
      background:conic-gradient(from 0deg, transparent, #00f0ff, #fff, transparent);
      animation:spinAura 0.9s linear infinite; opacity:0.45; pointer-events:none;
    }
  `;
  document.head.appendChild(st);
  const frame = document.createElement("div");
  frame.className = "edge-light-frame";
  document.body.appendChild(frame);

  // 2. Spin & Glow Light Effect on Every Search / Build Button Click
  document.querySelectorAll("button").forEach(btn => {
    btn.addEventListener("click", () => {
      btn.classList.add("btn-spin-glow");
      setTimeout(() => btn.classList.remove("btn-spin-glow"), 3500);
    });
  });

  // 3. 2526 Advanced Feature & Tech Power Matrix Panel
  const wrap = document.querySelector(".wrap") || document.body;
  const techCard = document.createElement("div");
  techCard.style.cssText = "margin-top:14px;padding:12px;background:rgba(11,19,36,0.92);border:1px solid #00f0ff;border-radius:14px;text-align:left;font-size:12px;";
  techCard.innerHTML = `
    <div style="color:#00f0ff;font-weight:bold;margin-bottom:6px;">⚡ 2526 OMEGA TECH & FEATURE MATRIX (ACTIVE)</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;color:#e2e8f0;">
      <div>🧠 <b>Infinite Brain:</b> Self-Distilling 0-Overflow IQ</div>
      <div>🪐 <b>Cosmic Guru:</b> Earth-to-Sky Live Telemetry</div>
      <div>📱 <b>Offline Edge AI:</b> Airplane-Mode Ready</div>
      <div>📄 <b>1-Tap PDF & TTS:</b> Hindi/Haryanvi Voice + Share</div>
      <div>🩺 <b>Auto-Surgeon:</b> Python + YAML + Kotlin Guard</div>
      <div>🛡️ <b>Z-Sentinel:</b> SHA-256 Verified Releases</div>
    </div>`;
  wrap.appendChild(techCard);
})();
