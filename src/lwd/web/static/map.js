/* Life Without Driving: public GTFS geometry on a locally served Leaflet map.
 * Street tiles are requested only for a visible map; no prefetch or offline tile cache.
 */
(function () {
  "use strict";

  function textNode(value) {
    var node = document.createElement("span");
    node.textContent = value;
    return node;
  }

  function coordinate(point) {
    return Array.isArray(point) && point.length === 2 &&
      Number.isFinite(point[0]) && Number.isFinite(point[1]) &&
      Math.abs(point[0]) <= 85.05112878 && Math.abs(point[1]) <= 180;
  }

  function visible(element) {
    var rect = element.getBoundingClientRect();
    return document.visibilityState !== "hidden" && rect.width > 0 && rect.height > 0 &&
      rect.bottom > 0 && rect.top < window.innerHeight && rect.right > 0 && rect.left < window.innerWidth;
  }

  function initialize(wrapper) {
    var element = wrapper.querySelector(".interactive-map");
    var fallback = wrapper.querySelector(".map-fallback");
    var status = wrapper.querySelector(".map-status");
    var reset = wrapper.querySelector(".map-reset");
    var map;
    if (!element || !window.L) {
      if (status) status.textContent = "Interactive controls are unavailable. The route-and-stop view remains available below.";
      return;
    }
    try {
      var data = JSON.parse(element.getAttribute("data-public-map"));
      if (!data || !Array.isArray(data.paths) || !Array.isArray(data.stops)) throw new Error("Invalid public map data");
      element.hidden = false;
      map = L.map(element, {
        preferCanvas: false, keyboard: true, trackResize: false,
        zoomControl: true, scrollWheelZoom: true, minZoom: 2, maxZoom: 19
      });
      var vectors = L.featureGroup().addTo(map);
      data.paths.forEach(function (path) {
        if (!Array.isArray(path.coordinates) || path.coordinates.length < 2 ||
            !path.coordinates.every(coordinate)) return;
        var color = /^#[0-9a-f]{6}$/i.test(path.color) ? path.color : "#476957";
        var routeLabel = "Route " + String(path.route_id || "not specified");
        var shapeLabel = path.geometry_kind === "gtfs_shape" ? "published route shape" : "schematic stop connections";
        L.polyline(path.coordinates, {
          color: color, weight: 3, opacity: 0.85,
          dashArray: path.geometry_kind === "gtfs_shape" ? null : "6 5"
        }).bindTooltip(textNode(routeLabel + " — " + shapeLabel), {sticky: true}).addTo(vectors);
      });
      data.stops.forEach(function (stop) {
        if (!coordinate([stop.lat, stop.lon])) return;
        var label = String(stop.label || stop.name || "Published stop");
        var marker = L.circleMarker([stop.lat, stop.lon], {
          radius: 5, color: "#315b50", weight: 1.5, fillColor: "#fffdf4",
          fillOpacity: 1, className: "map-stop-marker"
        }).bindPopup(textNode(label)).bindTooltip(textNode(label), {direction: "top"});
        marker.on("add", function () {
          var icon = marker.getElement();
          if (!icon) return;
          icon.setAttribute("tabindex", "0");
          icon.setAttribute("role", "button");
          icon.setAttribute("aria-label", label);
          icon.setAttribute("data-stop", String(stop.name || label));
          icon.addEventListener("keydown", function (event) {
            if (event.key === "Enter" || event.key === " ") {
              event.preventDefault();
              event.stopPropagation();
              marker.openPopup();
            }
          });
          icon.addEventListener("focus", function () { marker.openTooltip(); });
          icon.addEventListener("blur", function () { marker.closeTooltip(); });
        });
        marker.addTo(vectors);
      });
      var bounds = vectors.getBounds();
      if (!bounds.isValid()) throw new Error("No usable public coordinates");
      var originalBounds = bounds.pad(0.08);
      var fit = function () { map.fitBounds(originalBounds, {padding: [22, 22], maxZoom: 15, animate: false}); };
      fit();
      var tilesFailed = false;
      var tiles = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>',
        maxZoom: 19, noWrap: true, keepBuffer: 0, updateWhenIdle: true, updateWhenZooming: false,
        detectRetina: false, referrerPolicy: "strict-origin-when-cross-origin"
      });
      tiles.on("tileerror", function () {
        if (!tilesFailed && status) status.textContent = "Street background is unavailable or incomplete. Routes and stops remain interactive.";
        tilesFailed = true;
      });
      tiles.on("load", function () {
        if (!tilesFailed && status) status.textContent = "Street map with published routes and stops. Use the zoom controls or drag to explore.";
      });
      if (status) status.textContent = "Published routes and stops are interactive. Loading the street background…";
      tiles.addTo(map);
      if (fallback) fallback.hidden = true;
      if (reset) {
        reset.hidden = false;
        reset.addEventListener("click", fit);
      }
      if ("ResizeObserver" in window) {
        new ResizeObserver(function () {
          if (visible(wrapper)) map.invalidateSize({pan: false});
        }).observe(element);
      } else {
        window.addEventListener("resize", function () {
          if (visible(wrapper)) map.invalidateSize({pan: false});
        }, {passive: true});
      }
    } catch (error) {
      if (map) map.remove();
      element.hidden = true;
      if (fallback) fallback.hidden = false;
      if (reset) reset.hidden = true;
      if (status) status.textContent = "Interactive controls are unavailable. The route-and-stop view remains available below.";
    }
  }

  function start() {
    var pending = new Set(document.querySelectorAll(".combined-map"));
    var observer;
    function attempt(wrapper) {
      if (!pending.has(wrapper) || !visible(wrapper)) return;
      pending.delete(wrapper);
      if (observer) observer.unobserve(wrapper);
      initialize(wrapper);
    }
    if ("IntersectionObserver" in window) {
      observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) { if (entry.isIntersecting) attempt(entry.target); });
      }, {rootMargin: "0px", threshold: 0});
      pending.forEach(function (wrapper) { observer.observe(wrapper); });
    } else {
      var check = function () { pending.forEach(attempt); };
      window.addEventListener("scroll", check, {passive: true});
      window.addEventListener("resize", check, {passive: true});
      check();
    }
    document.addEventListener("visibilitychange", function () { pending.forEach(attempt); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start, {once: true});
  else start();
}());
