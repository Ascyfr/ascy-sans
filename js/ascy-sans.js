/*!
 * Ascy Sans by Ascy
 * repo     https://github.com/Ascyfr/ascy-sans
 * author   https://ascy.is-a.dev/
 * license  Ascy Sans License 1.0 (ASY-1.0), credit required, no modification,
 *          no redistribution. See the LICENSE in the repo.
 *
 * Drop this on any page that uses the font and the credit shows up in the
 * visitor's console. CSS cannot write to the console, so it is one line of JS:
 *
 *   <script src="https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/js/ascy-sans.js"></script>
 */
(function () {
  if (window.__ascySans) return;
  window.__ascySans = 1;
  try {
    var pill = "font:700 13px/1.6 ui-sans-serif,system-ui;color:#131313;background:#e3b341;"
             + "padding:2px 8px;border-radius:999px";
    var dim = "color:#9b9694;font:400 12px/1.7 ui-monospace,SFMono-Regular,Menlo,monospace";
    var link = "color:#f5ece4;font:400 12px/1.7 ui-monospace,SFMono-Regular,Menlo,monospace";
    console.log("%cAscy Sans%c by Ascy\n%crepo    %c%chttps://github.com/Ascyfr/ascy-sans\n%cauthor  %c%chttps://ascy.is-a.dev/",
      pill, "", dim, link, "", dim, link, "");
  } catch (e) { /* console not available, nothing to do */ }
})();
