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
const packet = {"salt":"L5HWYKmXFEofM7yK5tFQ3w==","iv":"6Z+dw1irEIO1y9C1","data":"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"};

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
    const heading = fragment.content.querySelector('.resources-header h1');
    if (heading) heading.textContent = document.querySelector('#lab-resource-host h1').textContent;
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
