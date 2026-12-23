// Memeriksa email yang sedang dibuka (klik atau Enter). Selector mengikuti tampilan web Gmail.
let last = "", box;

function cover(text, color, button) {
  box?.remove();
  box = document.createElement("div");
  box.style.cssText = `position:fixed;inset:0;z-index:2147483647;background:${color};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:32px;text-align:center;white-space:pre-line;font:18px/1.6 system-ui`;
  box.textContent = text;
  if (button) {
    const b = document.createElement("button");
    b.textContent = button;
    b.onclick = () => { box.remove(); if (button === "Kembali ke kotak masuk") location.hash = "#inbox"; };
    box.append(b);
  }
  document.body.append(box);
}

function scan() {
  const subject = document.querySelector("h2.hP")?.innerText;
  const bodies = [...document.querySelectorAll(".a3s")];
  if (!subject || !bodies.length) {
    if (last) {
      last = "";
      box?.remove();
    }
    return;
  }
  const msg = {
    type: "email", subject,
    sender: [...document.querySelectorAll("span.gD")].map(e => `${e.innerText} <${e.getAttribute("email")}>`).join(", "),
    body: bodies.map(e => e.innerText).reverse().join("\n"),
    links: bodies.flatMap(e => [...e.querySelectorAll("a[href^=http]")].map(a => a.href))
  };
  const key = JSON.stringify(msg);
  if (key === last) return;
  last = key;
  cover("Memeriksa email…", "#14304a");
  chrome.runtime.sendMessage(msg, r => {
    if (key !== last) return;
    if (!r) return cover("Server pemeriksa tidak aktif. Email belum diperiksa.", "#14304a", "Tetap baca");
    if (!r.block) return box.remove();
    cover(
      `Email diblokir: terindikasi phishing\nSubjek: ${msg.subject}\nPengirim: ${msg.sender}\nLayer 1 (Naive Bayes): ${r.nb}% phishing\nLayer 2 (LLM): ${r.llm}. ${r.alasan}`,
      "#8f1d21",
      "Kembali ke kotak masuk"
    );
  });
}

let timer;
new MutationObserver(() => { clearTimeout(timer); timer = setTimeout(scan, 300); })
  .observe(document.body, { childList: true, subtree: true });