// The typing box on the script page.
const box = document.querySelector('#try');
const input = box.querySelector('textarea');
const drawn = box.querySelector('.lunya');

function show() {
  drawn.textContent = input.value;
}

input.addEventListener('input', show);
box.querySelector('form').addEventListener('change', (event) => {
  drawn.classList.toggle('upright', event.target.value === 'upright');
});
box.querySelector('.examples').addEventListener('click', (event) => {
  const { text } = event.target.closest('button')?.dataset ?? {};
  if (!text) return;
  input.value = text;
  show();
});
show();
