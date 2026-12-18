const redirectRegex = new RegExp('^https?://(?:www\.)?(example\.com/[^/]+)?$', 'i');

function getRedirectUrl(targetUrl, defaultUrl) {
  if (redirectRegex.test(targetUrl)) {
    return targetUrl;
  } else {
    return defaultUrl;
  }
}
