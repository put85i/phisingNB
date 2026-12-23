const url = decodeURIComponent(location.hash.slice(1));
const $ = id => document.getElementById(id);
$("url").textContent = url;

async function open_() {
  if (!/^https?:/.test(url)) return;
  await chrome.storage.session.set({ ["ok:" + url]: Date.now() + 15000 });
  location.replace(url);
}

chrome.runtime.sendMessage({ type: "url", url }, r => {
  if (r && !r.block) return open_();
  if (!r) {
    $("judul").textContent = "Server pemeriksa tidak aktif";
    $("info").textContent = "Jalankan python app.py, lalu muat ulang halaman ini.";
    $("lanjut").hidden = false;
    $("lanjut").onclick = open_;
    return;
  }
  document.body.className = "blocked";
  $("judul").textContent = "Diblokir: terindikasi phishing";
  $("info").textContent = `Layer 1, Naive Bayes: ${r.nb}% phishing. Layer 2, LLM: ${r.llm}. ${r.alasan}`;
});
