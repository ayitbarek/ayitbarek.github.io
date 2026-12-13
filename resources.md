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
const packet = {"salt":"om7U4UDeqNuJ5ty8ENYRwQ==","iv":"2yrBdrudooi0bEtF","data":"WnIrf6LyD1Jrm97PE8iT1oC35EaDvGLFP0yU0TnomTIHPmkWoTJ15h9puiTgeIP1oENrzVjXiQP5JTS8AstUl31zJ+HkrLreAqYrRmWjqwzs7K1JVXUL0YuL2Q9ApPc9N2D5FVEucxO0Kt+7DJ9Ng7elhiOrjKE1YtbEJW6/y9KzNPHHNYl23Qy73AOxkbWQeB/Ytpw5bUzgsUyv9/goNnCw98HpRBOPvW+n/1CKf7v0xQYs/Z9LgykRaP5rAFDXZe3Ks+E9B0bKmEWwuR4GblT2jUCvy/bLZei3I5YJEUH7+b91FwJc3MlS2WhuU3OvPe1EBdG0yj+6M8PlsM5SDznh8iIZLT5FGDfXI/yGk5vNxIQmPlnU6CbXQWOaBuUsFV2yMXTUM3kTXM0HP8dJfbNOcdTKJLS6uZF+g3e7isZb1ZYfmNgCFYe8LfBdF5pNvg4RMYfSGUD8aDl5WlKUNw/5+GuGwRSbPzkQnmYY1sLnV3opjkFgIHCBbsiuemv0rStd8KVdkuKT4MyzIzhYukQ78Bpal8hOVp2rAaB+BwTVMb7o7fRu/iL+Zqm4xv3Y/CeYMnTjId/K8ANFgon4mZLGOtpDZ8kU137sNjrVXsfwVbHjKv/d93O289Sh2+YpFXZr8mQ17A+jBzmw2lVEFDlAjjrEfoNz8mXhioMA4gCbtJkQKdG8aOu0TYR5ouLC2BTCdNHnXUW7u++cwL5vCxX96OC7CUjvBjczL70jeMD004+Eoq8dwvhI82Gz0AxltvgH5vYNlUD7nxyX3eEn98ODlQGNHVL5pI6oSBTod9kYNZXJ1+ZSots2h3U3ooJbSErc+VbeUHApZoXgy7O/mLOWTXLwfQjcIXEl+qWsAPQhztfJGyfyVShudkr3bOa+SWge2wuwjzV/HpjXLrqLgYfv0IAC4zsCFgJ9PpsmSOP5SqpmO/LNfjiZArDyOTpI3f8KvsoqNJl85ZGox1x854Bvnx7SJvwELH1+sUr2bAXTi8AaE4kWpV8Uh001U2NSchU7HdwWWAUFLsGC5XNOCzws0e4yYTPpamMzD6qNSobAMMAY6v7PYiwQSeHRzdzGITr+iYfib4cRxd8+0diiSAVUwKxDa0D7zcSz2fObCuAqdG/8IpjyXYDwCTW/7JQMkcdrxMgxJqsLjdsMxcv2O5WsuvqErG3/pIYx2QSbIDVTXFmF3eUvzNZvB8t9ZjGL5fsoMZ+xUKncSoVHyt1htAZRYd8S2gS6AnKkbr3D4KBipBSHA3jpoRExYljamRVWxm36pdBbqHSRe/rJ291aLZ6SdnB/sZXc34FgYJcuUMdK8kPY3UXE/QLzBhsBjQgDPqxoEQgVCGJydI7xMgoYGASS+O51GKOn26wgQCnm7aV9cbjkOdUBe8PZVHWeLJe214a7+DgSVFBJkHa+Fttq4Alk+vXgfzqr6nOedpgmp5+es6AIiwAwiZf55w5SKpUWszw7tJBl2jR/MJAn8OPD1bu0qL8QOi2avDuIDlUisxuPzw0oHxsUZeQUEkybd4ciDxY511gviANR5OMSwM5Wjg7hJ/le4Cfgwc6QBqRhGfLwpHwMXKzEA8hnAXcIJN9OANEse6wLALS0HZxVW8kL7+cbnoafvNh7cq4ieFL2+5/m4bOHv8znRdNgmAd5c0a0/pGASnGKrZE8zwoZkGikbPqRD1X3o0jiXBU76fGE5KOxEABICdZEWYraeH3neEZfubAp0jvbZLqqyLDVcKh8tbWoa5NL2Efo8PMsOfcg2D1FJT4P/EHUg7zbbI/oDWVXpGD2k3SCeD738+XsTyd4El6/Otyo4/ZOIYRvxUHKA8xSnSKKp/MELX4qRSPEIZb9Rp0IyXsfd/Pj0niEqekywl/6BaJccUCGl+Jbs5cyMLPzVzkRPvhUS53RceWGJrFjwJyUYMWvYnleYyjmMr2393iyzVCHKZ0VnJ9g7+ZYP2kfSGnyrftGn/I0ncpZpyzQ5mmON3r4+jv0z1J78QnOKU8mj9+wmTYltq/raLJCGFa62ysPOkbAjhRTEPreqiDA+sVKBI+u372RAHO32W3/FyMtfmJXfRiK7dOKVVnEQKjsC45CLLgWlFhyjBODK58lzrSvWygDup1SUyWXF+ygYlfjrG/IiqUXiq/+eP/IXNPKHKmas1kj6sqgkmGa5NBj4AAGvzkXX7KzrcTf3bMr5Yxbqe9vBxvhW8t/PePCGgn06v2neUfUUGLG6OFQ9kAIBpMdr1Q2uj5PqWva8D1nwyCpgu8JCL6LP/7XMsE1rsBWTjliPIY//SQsi8RyzxSUJMpjg8TQc+tZ+upYNbn/EPnv5M6pdiBL/rd+lDh+ZAeGx1RuUwrWeI9vJdYqMQas7qhvWDtPG3wJSOUtXFtsKzwrwO5uw5xpwCJjTnTBnCnK93MkbrMTtMIBnGdvMfTHoXde5UKReo2MXu4n2DaldWHALfxQ4+xVM62JoiP9MTiBjrZXkMXmy1OQEnKB+HRmhlz7MU1MVIjwUnsom09GPSWjGSthW9+HEWmrgYaTmstK2/ATLie84JS5lk8x/Tpega5fBNN0QFcLHif67JS6dDre3vMmkA16ixqNXhfoHu1IO85zV1bAwquHoPB7uhQZ9YCN+BHTJOz080qQ8XJyZJiTDF0SJFSCZMfulL3hZ0MNQBz8vs+t7PF2QzQbuwUPOfyOHj3UtWhdL0XOXruoZKK7UgeX6ZD6G9zRWEAz1/dT/qW5suCCsKdO6VhllBybDIL21ygbr5/uFLz8J/nLYEht"};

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
