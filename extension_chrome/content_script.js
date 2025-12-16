let ultimoInput = null;

document.addEventListener('click', (e) => {
  // Si click es sobre botón o icono de búsqueda conocido, grabar 'intro'
  if (esBotonBusqueda(e.target)) {
    const selectorInfo = detectarSelector(e.target);
    guardarAccion({
      tipo: 'intro',
      selector: selectorInfo
    });
    return;
  }

  // Si click no es botón búsqueda, grabar click normal
  const selectorInfo = detectarSelector(e.target);
  guardarAccion({
    tipo: 'click',
    selector: selectorInfo
  });
});

document.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    procesarInput(e.target);
  }
});

document.addEventListener('blur', (e) => {
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') {
    procesarInput(e.target);
  }
}, true);

// Escuchar envíos de formulario para detectar búsqueda vía submit
document.addEventListener('submit', (e) => {
  const form = e.target;
  if (!(form instanceof HTMLFormElement)) return;

  // Buscar input text dentro del form para tener selector
  const inputBusqueda = form.querySelector('input[type="text"], input[type="search"]');
  if (inputBusqueda) {
    const selectorInfo = detectarSelector(inputBusqueda);
    guardarAccion({
      tipo: 'intro',
      selector: selectorInfo
    });
  }
});

function procesarInput(elemento) {
  const texto = elemento.value;
  if (!texto) return;

  ultimoInput = elemento; // Guardamos referencia para detectar clicks posteriores

  const selectorInfo = detectarSelector(elemento);
  guardarAccion({
    tipo: 'textInput',
    selector: selectorInfo,
    valor: texto
  });
}

// Heurísticas para detectar botón o icono de búsqueda Google/YouTube
function esBotonBusqueda(el) {
  if (!el) return false;

  // Buscar hasta 3 niveles padres para no perder el objetivo
  for(let i=0; i<3 && el; i++, el=el.parentElement) {
    // ID típico Google barra de búsqueda lupa
    if (el.id === 'search-icon-legacy') return true; // YouTube

    // Botón submit en formulario
    if (el.tagName === 'BUTTON' && (el.type === 'submit' || el.type === 'button')) {
      if (el.getAttribute('aria-label')?.toLowerCase().includes('buscar')) return true;
      if (el.querySelector('svg')) return true; // botón con icono svg es común en Google
    }

    // Elementos con role botón y aria-label buscar
    if (el.getAttribute('role') === 'button' && el.getAttribute('aria-label')?.toLowerCase().includes('buscar')) return true;

    // Otros casos específicos (span con icono lupa en Google)
    if (el.tagName === 'SPAN' && el.getAttribute('aria-label') === 'Buscar') return true;
  }
  return false;
}

function detectarSelector(el) {
  if (el.id) return { tipo: 'id', valor: el.id };
  if (el.tagName === 'A' && el.innerText.trim()) return { tipo: 'linkText', valor: el.innerText.trim() };
  if (el.name) return { tipo: 'name', valor: el.name };
  return { tipo: 'xpath', valor: generarXPath(el) };
}

function guardarAccion(accion) {
  chrome.storage.local.get(['acciones'], (data) => {
    const acciones = data.acciones || [];
    acciones.push(accion);
    chrome.storage.local.set({ acciones });
  });
}

function generarXPath(el) {
  if (el.id) return `//*[@id="${el.id}"]`;
  const partes = [];
  while (el && el.nodeType === Node.ELEMENT_NODE) {
    let index = 1;
    let hermano = el.previousSibling;
    while (hermano) {
      if (
        hermano.nodeType === Node.ELEMENT_NODE &&
        hermano.nodeName === el.nodeName
      ) index++;
      hermano = hermano.previousSibling;
    }
    partes.unshift(`${el.nodeName.toLowerCase()}[${index}]`);
    el = el.parentNode;
  }
  return '/' + partes.join('/');
}
