const regex = /^[a-zA-Z0-9-]+\.$/;
const urlParams = new URLSearchParams(window.location.search);
const target = urlParams.get('target');

if (regex.test(target)) {
    window.location.href = target;
} else {
    window.location.href = '/';
}
