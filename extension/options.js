const ids = ["showBar", "desktopAlerts", "ntfyTopic"];
const defaults = { showBar: true, desktopAlerts: true, ntfyTopic: "" };

chrome.storage.local.get(defaults, (s) => {
  document.getElementById("showBar").checked = s.showBar;
  document.getElementById("desktopAlerts").checked = s.desktopAlerts;
  document.getElementById("ntfyTopic").value = s.ntfyTopic;
});

document.getElementById("random").addEventListener("click", () => {
  const bytes = crypto.getRandomValues(new Uint8Array(9));
  const rand = Array.from(bytes, (b) => "abcdefghijkmnopqrstuvwxyz23456789"[b % 33]).join("");
  document.getElementById("ntfyTopic").value = "claude-usage-" + rand;
});

document.getElementById("save").addEventListener("click", () => {
  const topic = document.getElementById("ntfyTopic").value.trim();
  if (topic && !/^[A-Za-z0-9_-]{8,64}$/.test(topic)) {
    document.getElementById("status").textContent = "Topic: 8–64 letters, numbers, - or _";
    return;
  }
  chrome.storage.local.set(
    {
      showBar: document.getElementById("showBar").checked,
      desktopAlerts: document.getElementById("desktopAlerts").checked,
      ntfyTopic: topic,
    },
    () => {
      document.getElementById("status").textContent = "Saved";
      setTimeout(() => (document.getElementById("status").textContent = ""), 1500);
    }
  );
});
