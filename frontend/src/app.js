const el = id => document.getElementById(id);
let documents = [];
function render() {
  const query = el('search').value.trim().toLowerCase();
  const category = el('category').value;
  const filtered = documents.filter(d => (!category || d.category === category) && `${d.title} ${d.id}`.toLowerCase().includes(query));
  el('rows').replaceChildren();
  for (const d of filtered) {
    const row = document.createElement('tr');
    const title = document.createElement('td'); title.textContent = d.title;
    const id = document.createElement('small'); id.textContent = d.id; title.append(id); row.append(title);
    for (const value of [d.category, d.version, d.date]) { const cell = document.createElement('td'); cell.textContent = value; row.append(cell); }
    const status = document.createElement('td'); const tag = document.createElement('span'); tag.className = 'tag' + (d.status === 'Vigente' ? '' : ' review'); tag.textContent = d.status; status.append(tag); row.append(status); el('rows').append(row);
  }
  el('count').textContent = `Mostrando ${filtered.length} de ${documents.length} documentos`;
}
async function load() {
  el('health').className = 'pill'; el('health').textContent = 'Comprobando API…';
  el('message').textContent = '';
  try {
    const [health, catalog] = await Promise.all([fetch('/health', {cache:'no-store'}), fetch('/api/documentos', {cache:'no-store'})]);
    if (!health.ok || !catalog.ok) throw Error('Respuesta HTTP no válida');
    const h = await health.json(); const data = await catalog.json();
    if (h.status !== 'ok' || !Array.isArray(data.documentos)) throw Error('Datos inválidos');
    documents = data.documentos;
    const categories = [...new Set(documents.map(d => d.category))].sort();
    const previous = el('category').value; el('category').replaceChildren(new Option('Todas las categorías',''));
    categories.forEach(c => el('category').add(new Option(c,c))); el('category').value = categories.includes(previous) ? previous : '';
    el('total').textContent = documents.length; el('categories').textContent = categories.length; el('current').textContent = documents.filter(d=>d.status==='Vigente').length;
    el('health').className = 'pill ok'; el('health').textContent = '● API operativa · v' + h.version; render();
  } catch (error) {
    documents = []; ['total','categories','current'].forEach(id=>el(id).textContent='—'); render();
    el('health').className = 'pill bad'; el('health').textContent = '● API no disponible'; el('message').textContent = 'No se pudo consultar el catálogo. Verifica los servicios y vuelve a intentar.';
  }
}
el('search').addEventListener('input',render); el('category').addEventListener('change',render); el('refresh').addEventListener('click',load); load();
