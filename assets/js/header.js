// Close the header dropdowns (language, menu) on outside click, Escape,
// choosing a link, or opening the other dropdown.
(function () {
  var dds = Array.prototype.slice.call(document.querySelectorAll(".dd"));
  function closeAll(except) {
    dds.forEach(function (d) { if (d !== except) d.removeAttribute("open"); });
  }
  dds.forEach(function (d) {
    d.addEventListener("toggle", function () { if (d.open) closeAll(d); });
    d.querySelectorAll(".dd__panel a").forEach(function (a) {
      a.addEventListener("click", function () { d.removeAttribute("open"); });
    });
  });
  document.addEventListener("click", function (ev) {
    if (!ev.target.closest(".dd")) closeAll();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    var open = document.querySelector(".dd[open]");
    if (open) { open.removeAttribute("open"); open.querySelector("summary").focus(); }
  });
})();
