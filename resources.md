---
layout: default
title: Lab Resources
permalink: /resources/
---
{% raw %}


<style>
.lab-resources { max-width: 1370px; margin: 0 auto 44px; color: #203a4e; font: 17px/1.6 Arial, sans-serif; }
.lab-resources .resources-header { padding: clamp(26px, 4vw, 54px) 7%; background: linear-gradient(110deg, #d9edff, #edf7ff); border-top: 4px solid #00539f; }
.lab-resources .resources-header p { margin: 0; color: #00539f; font-weight: 600; }
.lab-resources h1, .lab-resources h2 { color: #103b60; font-family: Georgia, serif; font-weight: normal; text-align: left; border: 0; }
.lab-resources h1 { font-size: clamp(40px, 5vw, 68px); margin: 8px 0; }
.lab-resources h1::after { content: ""; display: block; width: 70px; height: 4px; margin-top: 12px; background: #ffd200; }
.lab-resources .resources-body { margin: 32px 7%; max-width: 78ch; }
.lab-resources section + section { margin-top: 32px; padding-top: 8px; border-top: 1px solid #c4dbe9; }
.lab-resources dt { font-weight: 600; margin-top: 14px; }
.lab-resources dd { margin-left: 0; }
.lab-resources a { color: #004b89; text-underline-offset: 3px; }

.resource-gate {margin:30px 7%;max-width:32em}
.resource-gate input,.resource-gate button {font:inherit;padding:.5em .8em;margin:.3em 0}
.resource-gate button {background:#00539b;color:white;border:0;border-radius:4px;cursor:pointer}
</style>
<div id="lab-resource-host" class="lab-resources">
  <div class="resources-header"><h1>Lab Resources</h1></div>
  <form class="resource-gate" id="resource-login">
    <p>Enter the shared lab password to access our analysis workflows and reference materials.</p>
    <label for="lab-password">Lab password</label><br>
    <input type="password" id="lab-password" autocomplete="current-password" required>
    <button type="submit">Unlock resources</button>
    <p id="resource-status" role="status"></p>
    <noscript>Enable JavaScript to unlock this page.</noscript>
  </form>
</div>
<script>
(() => {
const packet = {"salt":"SVvCPeFhNMYJoH8u0FZcRg==","iv":"ehOujRqQojSW3YbT","data":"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"};

async function unlockKey(password, salt, usage) {
  const secret = await crypto.subtle.importKey('raw', new TextEncoder().encode(password), 'PBKDF2', false, ['deriveKey']);
  return crypto.subtle.deriveKey({name:'PBKDF2', salt, iterations:600000, hash:'SHA-256'}, secret,
    {name:'AES-GCM', length:256}, false, [usage]);
}

const bytes = text => Uint8Array.from(atob(text), ch => ch.charCodeAt(0));
const form = document.getElementById('resource-login');
form.addEventListener('submit', async event => {
  event.preventDefault();
  const field = document.getElementById('lab-password');
  const status = document.getElementById('resource-status');
  const button = form.querySelector('button');
  button.disabled = true;
  status.textContent = 'Unlocking…';
  try {
    const key = await unlockKey(field.value, bytes(packet.salt), 'decrypt');
    const plain = await crypto.subtle.decrypt({name:'AES-GCM', iv:bytes(packet.iv)}, key, bytes(packet.data));
    const fragment = document.createElement('template');
    fragment.innerHTML = new TextDecoder().decode(plain);
    field.value = '';
    document.getElementById('lab-resource-host').replaceWith(fragment.content);
  } catch {
    status.textContent = 'Could not unlock the page. Check the password and try again.';
    field.focus();
  } finally { button.disabled = false; }
});
})();
</script>
{% endraw %}
