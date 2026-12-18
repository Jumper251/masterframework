const target = new URLSearchParams(window.location.search).get('target');

const pattern = /^[a-zA-Z0-9-]+\.$/;

if (pattern.test(target)) {
  window.location.href = target;
} else {
  window.location.href = '/';
}
