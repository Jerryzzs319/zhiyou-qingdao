(function () {
  function normalizeBaseUrl(url) {
    return (url || "").replace(/\/+$/, "");
  }

  function getDefaultApiBase() {
    var isHttp = window.location.protocol === "http:" || window.location.protocol === "https:";
    var host = window.location.hostname;

    if (isHttp && host && host !== "localhost" && host !== "127.0.0.1") {
      return normalizeBaseUrl(window.location.origin.replace(/\/+$/, ""));
    }

    return "http://localhost:8000";
  }

  function getConfiguredApiBase() {
    var params = new URLSearchParams(window.location.search);
    var queryValue = params.get("apiBase");
    var storedValue = window.localStorage.getItem("api_base_url");
    return normalizeBaseUrl(queryValue || storedValue || getDefaultApiBase());
  }

  window.API_BASE_URL = getConfiguredApiBase();
  window.buildApiUrl = function (path) {
    if (!path) return window.API_BASE_URL;
    return window.API_BASE_URL + (path.startsWith("/") ? path : "/" + path);
  };
})();
