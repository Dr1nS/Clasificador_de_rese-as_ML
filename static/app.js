async function analizar() {
  const texto = document.getElementById('texto').value.trim();
  if (!texto) return;

  const btn     = document.getElementById('analizar');
  const spinner = document.getElementById('spinner');
  const result  = document.getElementById('resultado');

  btn.disabled = true;
  spinner.classList.remove('hidden');
  result.classList.add('hidden');

  try {
    const res = await fetch('/predecir', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ texto }),
    });
    if (!res.ok) throw new Error('Error en la petición');
    const data = await res.json();

    document.getElementById('emoji').textContent = data.emoji;
    document.getElementById('conf-positivo').textContent = data.confianza.positivo ?? '—';
    document.getElementById('conf-negativo').textContent = data.confianza.negativo ?? '—';
    result.classList.remove('hidden');
  } catch (e) {
    alert('Error: ' + (e.message || e));
  } finally {
    btn.disabled = false;
    spinner.classList.add('hidden');
  }
}

document.getElementById('analizar').addEventListener('click', analizar);
document.getElementById('texto').addEventListener('keydown', (e) => {
  if (e.ctrlKey && e.key === 'Enter') analizar();
});
