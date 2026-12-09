/* AIMCOOP ERP prototype: small interactions only (menu drawer, tabs, row links, toasts). */
(function () {
  var body = document.body;

  document.querySelectorAll('[data-menu]').forEach(function (el) {
    el.addEventListener('click', function () { body.classList.toggle('nav-open'); });
  });

  // Tabs: buttons with data-tab="group-i" show panels with data-panel="group-i".
  // Tabs with data-filter filter rows of the table in the same card by data-status.
  document.querySelectorAll('.tabs').forEach(function (bar) {
    var group = bar.getAttribute('data-group');
    bar.querySelectorAll('.tab').forEach(function (tab) {
      tab.addEventListener('click', function () {
        bar.querySelectorAll('.tab').forEach(function (t) { t.classList.remove('on'); t.setAttribute('aria-selected', 'false'); });
        tab.classList.add('on'); tab.setAttribute('aria-selected', 'true');
        var key = tab.getAttribute('data-tab');
        document.querySelectorAll('[data-panel^="' + group + '-"]').forEach(function (p) {
          p.hidden = p.getAttribute('data-panel') !== key;
        });
        var f = tab.getAttribute('data-filter');
        if (f !== null) {
          var scope = bar.closest('.card') || document;
          scope.querySelectorAll('tbody tr[data-status]').forEach(function (tr) {
            tr.hidden = f !== 'all' && tr.getAttribute('data-status') !== f;
          });
        }
      });
    });
  });

  // Whole-row links
  document.querySelectorAll('tr[data-href]').forEach(function (tr) {
    tr.style.cursor = 'pointer';
    tr.addEventListener('click', function (e) {
      if (e.target.closest('a,button,input,select')) return;
      window.location.href = tr.getAttribute('data-href');
    });
  });

  // Toasts
  var toast = document.querySelector('.toast');
  var timer;
  function show(msg) {
    if (!toast) return;
    toast.querySelector('span').textContent = msg;
    toast.hidden = false;
    clearTimeout(timer);
    timer = setTimeout(function () { toast.hidden = true; }, 3200);
  }
  document.querySelectorAll('[data-toast]').forEach(function (el) {
    el.addEventListener('click', function (e) {
      e.preventDefault();
      show(el.getAttribute('data-toast'));
      var go = el.getAttribute('data-go');
      if (go) setTimeout(function () { window.location.href = go; }, 900);
    });
  });
  document.querySelectorAll('form').forEach(function (f) {
    f.addEventListener('submit', function (e) { e.preventDefault(); });
  });

  // Queue rows that switch the detail panel (LN-04)
  function showPane(id) {
    var pane = document.querySelector('[data-pane="' + id + '"]');
    if (!pane) return;
    document.querySelectorAll('[data-pane]').forEach(function (p) { p.hidden = p !== pane; });
    document.querySelectorAll('[data-pane-row]').forEach(function (r) { r.classList.toggle('sel', r.getAttribute('data-pane-row') === id); });
  }
  document.querySelectorAll('[data-pane-go]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); showPane(a.getAttribute('data-pane-go')); });
  });
  document.querySelectorAll('tr[data-pane-row]').forEach(function (tr) {
    tr.style.cursor = 'pointer';
    tr.addEventListener('click', function () { showPane(tr.getAttribute('data-pane-row')); });
  });
  var hashLink = location.hash && document.querySelector('[data-pane-go][href="' + location.hash + '"]');
  if (hashLink) showPane(hashLink.getAttribute('data-pane-go'));

  // Report preview selection
  document.querySelectorAll('[data-preview]').forEach(function (b) {
    b.addEventListener('click', function () {
      var id = b.getAttribute('data-preview');
      document.querySelectorAll('.report').forEach(function (r) { r.classList.toggle('on', r.id === 'r-' + id); });
      document.querySelectorAll('[data-pv]').forEach(function (p) { p.hidden = p.getAttribute('data-pv') !== id; });
    });
  });
})();
