'use strict';
const $ = (s) => document.querySelector(s);
const esc = (s) =>
  String(s ?? '').replace(
    /[&<>"']/g,
    (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c],
  );
const button =
  'rounded-xl bg-emerald-900 px-5 py-3 text-sm font-semibold text-white hover:bg-emerald-800';
const secondary =
  'rounded-xl border border-stone-300 px-4 py-2 text-sm font-semibold hover:bg-stone-100';
const badge =
  'inline-block rounded-full bg-emerald-50 px-3 py-1 text-xs font-semibold text-emerald-900';
let session = { user: null, csrf: '', today: '' };
let routeVersion = 0;
function notify(message, error = false) {
  $('#notice').className = 'mx-auto max-w-7xl px-6 pt-4';
  $('#notice').innerHTML = /* HTML */ `<div
    class="rounded-xl p-4 ${error ? 'bg-red-50 text-red-800' : 'bg-emerald-50 text-emerald-900'}"
  >
    ${esc(message)}
  </div>`;
}
async function api(params = {}, data = null) {
  const response = await fetch(
    'api.php' + (data ? '' : '?' + new URLSearchParams(params)),
    data
      ? {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'X-CSRF-Token': session.csrf },
          body: JSON.stringify(data),
        }
      : { cache: 'no-store' },
  );
  let body;
  try {
    body = await response.json();
  } catch {
    throw Error('El servidor no respondió correctamente. Verifica PHP y SQLite.');
  }
  if (!response.ok) throw Error(body.error || 'No se pudo completar la operación.');
  return body;
}
async function refreshSession() {
  session = await api({ view: 'session' });
  $('#account').innerHTML = session.user
    ? /* HTML */ `<span class="text-stone-500">${esc(session.user.name)}</span>
        <button id="logout" class="ml-3 underline">Salir</button>`
    : /* HTML */ `<a class="${button}" href="#login">Entrar</a>`;
  if ($('#logout'))
    $('#logout').onclick = async () => {
      try {
        await api({}, { action: 'logout' });
        await refreshSession();
        location.hash = 'catalog';
        await render();
      } catch (e) {
        notify(e.message, true);
      }
    };
}
function heading(eyebrow, title, description = '') {
  return /* HTML */ `<div class="py-10">
    <p class="mb-3 text-xs font-bold uppercase tracking-widest text-emerald-800">${eyebrow}</p>
    <h1 class="text-5xl">${title}</h1>
    <p class="mt-4 max-w-2xl text-stone-500">${description}</p>
  </div>`;
}
function input(name, label, value = '', type = 'text', extra = '') {
  return /* HTML */ `<label
    >${label}<input name="${name}" type="${type}" value="${esc(value)}" ${extra} required
  /></label>`;
}
function formHandler(selector, handler) {
  $(selector).onsubmit = async (e) => {
    e.preventDefault();
    const b = e.target.querySelector('button[type="submit"]');
    b.disabled = true;
    try {
      await handler(Object.fromEntries(new FormData(e.target)));
    } catch (error) {
      notify(error.message, true);
    } finally {
      b.disabled = false;
    }
  };
}
function requireLogin() {
  if (session.user) return true;
  $('#app').innerHTML =
    heading(
      'Tu comunidad',
      'Inicia sesión para continuar',
      'Necesitas una cuenta para compartir ejemplares y gestionar préstamos.',
    ) + /* HTML */ `<a href="#login" class="${button}">Iniciar sesión</a>`;
  return false;
}
const colors = [
  'bg-emerald-900',
  'bg-orange-800',
  'bg-slate-800',
  'bg-indigo-900',
  'bg-rose-900',
  'bg-teal-800',
];
function cover(b, large = false) {
  return /* HTML */ `<div
    class="book-cover ${colors[(b.id - 1) % colors.length]} rounded-r-xl text-white p-9 flex flex-col justify-between ${large ? 'max-w-xs w-full' : 'w-full'}"
  >
    <span class="text-xs uppercase tracking-widest opacity-70">${esc(b.genre)}</span
    ><span class="serif text-4xl leading-tight">${esc(b.title)}</span
    ><span class="text-sm opacity-80">${esc(b.author)}</span>
  </div>`;
}
async function catalog(token) {
  const data = await api({ view: 'catalog' });
  if (token !== routeVersion) return;
  $('#app').innerHTML = /* HTML */ `<section class="grid gap-8 py-12 md:grid-cols-3 md:py-16">
      <div class="md:col-span-2">
        <p class="text-xs font-bold tracking-widest text-emerald-800 uppercase">
          La próxima historia está cerca
        </p>
        <h1 class="mt-5 text-6xl md:text-7xl leading-none">
          Los buenos libros<br /><span class="text-emerald-800">siguen su camino.</span>
        </h1>
        <p class="mt-6 max-w-lg text-stone-500 leading-relaxed">
          Encuentra tu próxima lectura, comparte lo que ya leíste y conecta con otros estudiantes.
          Un libro puede abrir muchas puertas.
        </p>
        <a href="#new" class="${button} inline-block mt-7">Comparte un libro ↗</a>
      </div>
      <aside class="rounded-3xl bg-emerald-950 p-8 text-white self-center">
        <p class="text-xs uppercase tracking-widest text-emerald-200">Una biblioteca entre todos</p>
        <p class="serif text-6xl mt-6">
          ${data.books.reduce((n, b) => n + Number(b.available), 0)}
        </p>
        <p class="mt-2 text-emerald-100">ejemplares disponibles</p>
        <div class="border-t border-emerald-800 mt-7 pt-5 text-sm leading-relaxed text-emerald-100">
          01 · Encuentra un libro<br />02 · Solicita el préstamo<br />03 · Devuélvelo y sigue
          explorando
        </div>
      </aside>
    </section>
    <section class="border-t border-stone-200 pt-8">
      <div class="flex flex-wrap items-end justify-between gap-5">
        <div>
          <p class="text-xs tracking-widest text-stone-500 uppercase">Tu siguiente lectura</p>
          <h2 class="text-4xl mt-2">Explora el catálogo</h2>
        </div>
        <form id="search" class="flex flex-wrap gap-2">
          <label class="sr-only" for="q">Título o autor</label
          ><input id="q" name="q" placeholder="Buscar título o autor…" class="sm:w-64" /><button
            class="${button}"
            type="submit"
          >
            Buscar
          </button>
        </form>
      </div>
      <div class="my-6 flex flex-wrap gap-3 items-center">
        <label for="genre" class="sr-only">Género</label
        ><select id="genre" class="sm:w-52">
          <option value="">Todos los géneros</option>
          ${
            [...new Set(data.books.map((b) => b.genre))]
              .map(
                (g) => /* HTML */ `
                  <option>${esc(g)}</option>
                `,
              )
              .join('')
          }</select
        ><label class="flex items-center gap-2 font-normal"
          ><input id="available" class="w-auto" type="checkbox" /> Solo disponibles</label
        ><span id="count" class="ml-auto text-sm text-stone-500"></span>
      </div>
      <div id="books" class="grid gap-7 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4"></div>
    </section>`;
  let all = data.books;
  function draw() {
    const list = all.filter(
      (b) =>
        (!$('#genre').value || b.genre === $('#genre').value) &&
        (!$('#available').checked || b.available > 0),
    );
    $('#count').textContent = `${list.length} libros`;
    $('#books').innerHTML = list.length
      ? list
          .map(
            (b) =>
              /* HTML */ `<a href="#book/${b.id}" class="block group"
                >${cover(b)}
                <div class="mt-4 flex justify-between items-center">
                  <span class="text-xs text-stone-500">${esc(b.genre)}</span
                  ><span class="${badge}"
                    >${b.available > 0 ? `${b.available} disponible(s)` : 'Sin disponibilidad'}</span
                  >
                </div>
                <h3 class="font-semibold text-lg mt-3">${esc(b.title)}</h3>
                <p class="text-sm text-stone-500 mt-1">${esc(b.author)}</p></a
              >`,
          )
          .join('')
      : '<p class="py-10 text-stone-500">No encontramos libros con estos criterios. Prueba otra búsqueda.</p>';
  }
  draw();
  $('#genre').onchange = draw;
  $('#available').onchange = draw;
  formHandler('#search', async (d) => {
    all = (await api({ view: 'catalog', q: d.q })).books;
    draw();
  });
}
async function detail(id, token) {
  const { book: b, copies } = await api({ view: 'detail', id });
  if (token !== routeVersion) return;
  const admin = session.user?.role === 'admin';
  const editor = admin || session.user?.id === b.creator_id;
  $('#app').innerHTML = /* HTML */ `<a
      href="#catalog"
      class="inline-block mt-8 text-sm text-stone-500"
      >← Volver al catálogo</a
    >
    <div class="grid md:grid-cols-3 gap-10 py-10">
      <div>${cover(b, true)}</div>
      <div class="md:col-span-2">
        <span class="${badge}">${esc(b.genre)}</span>
        <h1 class="text-6xl mt-5">${esc(b.title)}</h1>
        <p class="text-xl text-stone-500 mt-4">${esc(b.author)}</p>
        <p class="mt-6 leading-relaxed whitespace-pre-wrap">
          ${esc(b.description) || 'Sin descripción.'}
        </p>
        <div class="flex flex-wrap gap-3 mt-6">
          ${editor ? /* HTML */ `<a class="${secondary}" href="#edit/${b.id}">Editar ficha</a>` : ''}${
            admin
              ? /* HTML */ `
                  <button class="${secondary}" data-action="book_delete" data-id="${b.id}">
                    Retirar libro
                  </button>
                `
              : ''
          }
        </div>
      </div>
    </div>
    <section class="border-t border-stone-200 pt-8">
      <h2 class="text-4xl">Ejemplares en la comunidad</h2>
      <div class="grid gap-4 mt-6">
        ${
          copies.length
            ? copies
                .map((c) => {
                  const owner = admin || session.user?.id === c.owner_id;
                  return /* HTML */ `<article
                    class="rounded-xl border border-stone-200 bg-white p-5 flex flex-wrap items-center justify-between gap-4"
                  >
                    <div>
                      <h3 class="font-semibold">Ejemplar #${c.id} · ${esc(c.owner)}</h3>
                      <p class="text-sm text-stone-500 mt-1">
                        ${esc(c.condition)} ·
                        ${c.status === 'available' ? 'Disponible' : 'Prestado'}
                      </p>
                    </div>
                    <div class="flex flex-wrap gap-3">
                      ${
                        c.status === 'available'
                          ? owner
                            ? /* HTML */ `
                                <button
                                  class="${secondary}"
                                  data-edit-copy="${c.id}"
                                  data-condition="${esc(c.condition)}"
                                >
                                  Editar estado físico
                                </button>
                                <button
                                  class="${secondary}"
                                  data-action="copy_delete"
                                  data-id="${c.id}"
                                >
                                  Retirar ejemplar
                                </button>
                              `
                            : /* HTML */ `
                                <button class="${button}" data-action="request" data-id="${c.id}">
                                  Solicitar préstamo
                                </button>
                              `
                          : ''
                      }
                    </div>
                  </article>`;
                })
                .join('')
            : '<p class="text-stone-500">Aún no hay ejemplares. Puedes compartir el primero.</p>'
        }
      </div>
    </section>
    ${
      session.user
        ? /* HTML */ `<section class="mt-10 max-w-lg">
            <h2 class="text-3xl mb-4">Tengo este libro para compartir</h2>
            <form id="copy-form" class="flex gap-3">
              <label class="flex-1"
                >Estado físico<select name="condition">
                  <option>Bueno</option>
                  <option>Nuevo</option>
                  <option>Usado</option>
                </select></label
              ><button type="submit" class="${button} self-end">Agregar ejemplar</button>
            </form>
          </section>`
        : /* HTML */ `<p class="mt-8">
            <a href="#login" class="underline">Inicia sesión</a> para solicitar o compartir libros.
          </p>`
    }`;
  if ($('#copy-form'))
    formHandler('#copy-form', async (d) => {
      await api({}, { action: 'copy_save', book_id: id, ...d });
      notify('Ejemplar agregado.');
      await render();
    });
  document.querySelectorAll('[data-edit-copy]').forEach(
    (el) =>
      (el.onclick = () => {
        modal(
          /* HTML */ `<h2 class="text-3xl mb-6">Estado físico del ejemplar</h2>
            <form id="copy-edit">
              <label
                >Condición<select name="condition">
                  ${
                    ['Bueno', 'Nuevo', 'Usado']
                      .map(
                        (v) => /* HTML */ `
                          <option ${el.dataset.condition === v ? 'selected' : ''}>${v}</option>
                        `,
                      )
                      .join('')
                  }
                </select></label
              ><button type="submit" class="${button} mt-5">Guardar</button>
            </form>`,
        );
        formHandler('#copy-edit', async (d) => {
          await api({}, { action: 'copy_save', id: el.dataset.editCopy, ...d });
          $('dialog').close();
          await render();
          notify('Ejemplar actualizado.');
        });
      }),
  );
  bindActions();
}
function modal(html) {
  document.querySelector('dialog')?.remove();
  const d = document.createElement('dialog');
  d.innerHTML = /* HTML */ `<button
      class="float-right text-sm underline"
      id="close-dialog"
      aria-label="Cerrar"
    >
      Cerrar</button
    >${html}`;
  document.body.append(d);
  $('#close-dialog').onclick = () => d.close();
  d.showModal();
}
function bindActions() {
  document.querySelectorAll('[data-action]').forEach(
    (el) =>
      (el.onclick = async () => {
        if (!session.user) {
          location.hash = 'login';
          return;
        }
        const action = el.dataset.action,
          id = el.dataset.id;
        if (action === 'approve' || action === 'return') {
          const fields =
            action === 'approve'
              ? input(
                  'delivered_at',
                  'Fecha de entrega',
                  session.today,
                  'date',
                  `max="${session.today}"`,
                ) + input('due_at', 'Devolución prevista', session.today, 'date')
              : input(
                  'returned_at',
                  'Fecha de devolución',
                  session.today,
                  'date',
                  `min="${esc(el.dataset.deliveredAt)}" max="${session.today}"`,
                );
          modal(
            /* HTML */ `<h2 class="text-3xl mb-6">
                ${action === 'approve' ? 'Aprobar y registrar entrega' : 'Confirmar devolución'}
              </h2>
              <p class="mb-5 text-stone-500">
                Registra la fecha del intercambio físico del ejemplar.
              </p>
              <form id="date-form" class="space-y-4">
                ${fields}<button type="submit" class="${button}">Confirmar</button>
              </form>`,
          );
          formHandler('#date-form', async (d) => {
            await api({}, { action, id, ...d });
            $('dialog').close();
            notify('Préstamo actualizado.');
            await render();
          });
          return;
        }
        if (
          ['book_delete', 'copy_delete', 'reject'].includes(action) &&
          !confirm('¿Confirmas esta operación? Se conservará el historial de préstamos.')
        )
          return;
        el.disabled = true;
        try {
          await api({}, { action, id });
          if (action === 'book_delete') location.hash = 'catalog';
          else await render();
          notify(
            action === 'request'
              ? 'Solicitud enviada. El prestador podrá aprobarla.'
              : 'Operación guardada.',
          );
        } catch (e) {
          notify(e.message, true);
        } finally {
          el.disabled = false;
        }
      }),
  );
}
function auth(register) {
  $('#app').innerHTML = /* HTML */ `<div class="max-w-lg mx-auto">
    ${
      heading(
        'Bienvenido a BookLoop',
        register ? 'Empieza a compartir' : 'Qué bueno verte',
        'Tu próxima lectura empieza aquí.',
      )
    }
    <form id="auth-form" class="space-y-5">
      ${
        register
          ? input(
              'name',
              'Nombre para mostrar',
              '',
              'text',
              'maxlength="80" autocomplete="name"',
            )
          : ''
      }${input('email', 'Correo electrónico', '', 'email', 'maxlength="254" autocomplete="email"')}${
        input(
          'password',
          'Contraseña',
          '',
          'password',
          register
            ? 'minlength="8" maxlength="64" autocomplete="new-password"'
            : 'autocomplete="current-password"',
        )
      }${
        register
          ? '<p class="text-sm text-stone-500">Usa de 8 a 64 caracteres, mayúscula, minúscula, número y símbolo.</p>'
          : ''
      }<button
        type="submit"
        class="${button} w-full"
      >
        ${register ? 'Crear cuenta' : 'Entrar'}
      </button>
    </form>
    <p class="mt-6 text-center text-sm">
      <a class="underline" href="#${register ? 'login' : 'register'}"
        >${register ? 'Ya tengo cuenta' : 'Crear una cuenta'}</a
      >
    </p>
  </div>`;
  formHandler('#auth-form', async (d) => {
    await api({}, { action: register ? 'register' : 'login', ...d });
    await refreshSession();
    location.hash = 'catalog';
    notify('Sesión iniciada.');
  });
}
async function bookForm(id, token) {
  if (!requireLogin()) return;
  let b = {};
  if (id) b = (await api({ view: 'detail', id })).book;
  if (token !== routeVersion) return;
  $('#app').innerHTML = /* HTML */ `<div class="max-w-2xl">
    ${
      heading(
        'Comparte conocimiento',
        id ? 'Editar ficha' : 'Un libro, nuevas manos',
        'Primero registra la ficha del libro. Después agrega tu ejemplar y su estado físico.',
      )
    }
    <form id="book-form" class="space-y-5">
      ${input('title', 'Título', b.title, 'text', 'maxlength="100"')}${input('author', 'Autor', b.author, 'text', 'maxlength="100"')}${input('genre', 'Género o área', b.genre, 'text', 'maxlength="50"')}<label
        >Descripción<textarea name="description" maxlength="2000" rows="4">
${esc(b.description)}</textarea>
      </label>
      <div class="flex gap-4">
        <button type="submit" class="${button}">Guardar ficha</button
        ><a class="${secondary}" href="#catalog">Cancelar</a>
      </div>
    </form>
  </div>`;
  formHandler('#book-form', async (d) => {
    const r = await api({}, { action: 'book_save', id, ...d });
    location.hash = `book/${r.id}`;
    notify('Ficha guardada. Agrega un ejemplar para ofrecerlo en préstamo.');
  });
}
async function dashboard(token) {
  if (!requireLogin()) return;
  const d = await api({ view: 'dashboard' });
  if (token !== routeVersion) return;
  const manage = (x) => session.user.role === 'admin' || session.user.id === x.owner_id;
  const active = d.loans.filter((l) => !l.returned_at);
  const overdue = active.filter((l) => l.due_at < session.today);
  const loanCard = (l) =>
    /* HTML */ `<article class="rounded-xl border border-stone-200 bg-white p-5">
      <div class="flex flex-wrap justify-between gap-4">
        <div>
          <h3 class="font-semibold text-lg">
            ${esc(l.title)} <span class="text-sm text-stone-500">#${l.copy_id}</span>
          </h3>
          <p class="text-sm text-stone-500 mt-2">${esc(l.owner)} → ${esc(l.borrower)}</p>
        </div>
        <span class="${badge}"
          >${l.returned_at ? 'Devuelto' : l.due_at < session.today ? 'Vencido' : 'Activo'}</span
        >
      </div>
      <p class="text-sm mt-4">
        Entrega: ${esc(l.delivered_at)} · Prevista:
        ${esc(l.due_at)}${l.returned_at ? ` · Devolución: ${esc(l.returned_at)}` : ''}
      </p>
      ${
        !l.returned_at && manage(l)
          ? /* HTML */ `
              <button
                class="${button} mt-4"
                data-action="return"
                data-id="${l.id}"
                data-delivered-at="${esc(l.delivered_at)}"
              >
                Registrar devolución
              </button>
            `
          : ''
      }
    </article>`;
  $('#app').innerHTML =
    heading(
      'Tu actividad',
      session.user.role === 'admin' ? 'Administrar préstamos' : 'Mis préstamos',
      'Solicitudes, entregas e historias que continúan.',
    ) +
    /* HTML */ `<div class="grid gap-4 sm:grid-cols-3 mb-10">
        ${[
          [active.length, 'Préstamos activos'],
          [d.requests.filter((r) => r.status === 'pending').length, 'Solicitudes pendientes'],
          [overdue.length, 'Devoluciones vencidas'],
        ]
          .map(
            ([n, t]) =>
              /* HTML */ `<div class="rounded-2xl bg-emerald-50 p-6">
                <p class="serif text-5xl text-emerald-900">${n}</p>
                <p class="text-sm mt-2">${t}</p>
              </div>`,
          )
          .join('')}
      </div>
      <section>
        <h2 class="text-3xl mb-5">Solicitudes</h2>
        <div class="grid gap-4">
          ${
            d.requests.length
              ? d.requests
                  .map(
                    (r) =>
                      /* HTML */ `<article
                        class="rounded-xl border border-stone-200 bg-white p-5 flex flex-wrap justify-between items-center gap-4"
                      >
                        <div>
                          <h3 class="font-semibold">${esc(r.title)} · Ejemplar #${r.copy_id}</h3>
                          <p class="text-sm text-stone-500 mt-1">
                            Solicita: ${esc(r.borrower)} ·
                            ${{ pending: 'Pendiente', approved: 'Aprobada', rejected: 'Rechazada' }[r.status]}
                          </p>
                        </div>
                        ${
                          r.status === 'pending' && manage(r)
                            ? /* HTML */ `
                                <div class="flex gap-2">
                                  <button class="${button}" data-action="approve" data-id="${r.id}">
                                    Aprobar y entregar
                                  </button>
                                  <button class="${secondary}" data-action="reject" data-id="${r.id}">
                                    Rechazar
                                  </button>
                                </div>
                              `
                            : ''
                        }
                      </article>`,
                  )
                  .join('')
              : '<p class="text-stone-500">Aún no tienes solicitudes. Explora el catálogo para comenzar.</p>'
          }
        </div>
      </section>
      <section class="mt-10">
        <h2 class="text-3xl mb-5">Préstamos activos</h2>
        <div class="grid gap-4">
          ${active.map(loanCard).join('') || '<p class="text-stone-500">No hay préstamos activos.</p>'}
        </div>
      </section>
      <section class="mt-10">
        <h2 class="text-3xl mb-5">Historial de devoluciones</h2>
        <div class="grid gap-4">
          ${
            d.loans
              .filter((l) => l.returned_at)
              .map(loanCard)
              .join('') || '<p class="text-stone-500">Tus devoluciones aparecerán aquí.</p>'
          }
        </div>
      </section>`;
  bindActions();
}
async function render() {
  const token = ++routeVersion;
  const [page, id] = location.hash.slice(1).split('/');
  try {
    if (page === 'book') await detail(Number(id), token);
    else if (page === 'new' || page === 'edit') await bookForm(Number(id) || 0, token);
    else if (page === 'login' || page === 'register') auth(page === 'register');
    else if (page === 'dashboard') await dashboard(token);
    else await catalog(token);
  } catch (e) {
    notify(e.message, true);
    $('#app').innerHTML =
      heading(
        'Algo salió mal',
        'No se pudo cargar esta vista',
        'Comprueba que inicializaste la base de datos y que el servidor sigue activo.',
      ) + /* HTML */ `<a href="#catalog" class="${secondary}">Volver al catálogo</a>`;
  }
}
window.addEventListener('hashchange', render);
refreshSession()
  .then(render)
  .catch((e) => {
    notify(e.message, true);
    $('#app').innerHTML = heading(
      'Preparación',
      'Falta conectar la base de datos',
      'Ejecuta php scripts/init.php y vuelve a cargar la página.',
    );
  });
