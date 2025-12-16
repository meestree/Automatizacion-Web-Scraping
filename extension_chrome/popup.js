function mostrarAcciones() {
  chrome.storage.local.get(['acciones'], (data) => {
    const acciones = data.acciones || [];
    document.getElementById('acciones-json').textContent = JSON.stringify(acciones, null, 2);
  });
}

function descargarAcciones() {
  chrome.storage.local.get(['acciones'], (data) => {
    const acciones = data.acciones || [];
    const blob = new Blob([JSON.stringify(acciones, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'acciones_grabadas.json';
    a.click();
    URL.revokeObjectURL(url);
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.getElementById('toggle-grabar');
  const btnDescargar = document.getElementById('descargar');

  // Cargar estado guardado
  const grabarEstado = localStorage.getItem('grabarActivo');
  if (grabarEstado === 'true') {
    toggle.checked = true;
  } else {
    toggle.checked = false;
  }

  // Mostrar acciones iniciales
  mostrarAcciones();

  // Escuchar toggle
  toggle.addEventListener('change', () => {
    localStorage.setItem('grabarActivo', toggle.checked);

    // Cuando activas la grabación, limpia las acciones para empezar fresh
    if (toggle.checked) {
      chrome.storage.local.set({ acciones: [] }, mostrarAcciones);
    } else {
      // Si se desactiva, solo refrescamos la vista (opcional)
      mostrarAcciones();
    }
  });

  // Escuchar botón descargar
  btnDescargar.addEventListener('click', () => {
    descargarAcciones();
  });
});
