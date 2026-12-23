const PAGE = chrome.runtime.getURL("check.html");

// Enter di address bar (atau klik tautan): tahan dulu di halaman pemeriksaan
chrome.webNavigation.onBeforeNavigate.addListener(async ({ tabId, url, frameId }) => {
  if (frameId !== 0 || !/^https?:/.test(url)) return;
  if (["localhost", "127.0.0.1", "mail.google.com"].includes(new URL(url).hostname)) return;
  const key = "ok:" + url;
  if ((await chrome.storage.session.get(key))[key] > Date.now()) return;
  chrome.tabs.update(tabId, { url: PAGE + "#" + encodeURIComponent(url) });
});

chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  fetch("http://127.0.0.1:5000/check", {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(msg)
  }).then(r => r.ok ? r.json() : Promise.reject()).then(reply).catch(() => reply(null));
  return true;
});
