const input = document.querySelector('#find');
const count = document.querySelector('.count');
const groups = [...document.querySelectorAll('.group')];

function filter() {
  const wanted = input.value.trim().toLowerCase();
  let shown = 0;
  groups.forEach((group) => {
    let any = false;
    group.querySelectorAll('li').forEach((item) => {
      const match = item.textContent.toLowerCase().includes(wanted);
      item.hidden = !match;
      any ||= match;
      shown += match;
    });
    group.hidden = !any;
  });
  count.textContent = shown
    ? `${shown} ${shown === 1 ? 'word' : 'words'}`
    : 'No word for that yet. The language is young.';
}
input.addEventListener('input', filter);
input.form.addEventListener('submit', (event) => event.preventDefault());
filter();
