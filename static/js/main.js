(function () {
  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  var typedEl = document.getElementById('typed-cmd');
  var outputEl = document.getElementById('hero-output');
  if (!typedEl || !outputEl) return;

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var command = 'whoami';

  function revealOutput() {
    outputEl.hidden = false;
  }

  if (reduceMotion) {
    typedEl.textContent = command;
    revealOutput();
    return;
  }

  var i = 0;
  function typeNext() {
    if (i <= command.length) {
      typedEl.textContent = command.slice(0, i);
      i++;
      setTimeout(typeNext, 90);
    } else {
      setTimeout(revealOutput, 300);
    }
  }
  typeNext();
})();
