/**
 * Cloudflare Pages Edge Middleware
 * 1. Instant 301 Short-Link Redirects (/r/<slug>) from clean subdomains (tv., story., clips.)
 *    directly to root domain https://curiovault.site/blog/... (zero interstitial/bridge page).
 * 2. Automatically isolates satellite subdomains for direct page views.
 */
const SHORT_REDIRECTS = {
  ramsay: 'https://curiovault.site/blog/gordon-ramsay-hot-ones/',
  conan: 'https://curiovault.site/blog/conan-obrien-hot-ones/',
  billie: 'https://curiovault.site/blog/billie-eilish-hot-ones/',
  pedro: 'https://curiovault.site/blog/pedro-pascal-hot-ones/',
  pratt: 'https://curiovault.site/blog/chris-pratt-graham-norton/',
  emmastone: 'https://curiovault.site/blog/emma-stone-fallon-lipsync/',
  aaron: 'https://curiovault.site/blog/key-peele-substitute-teacher/',
  umbrella: 'https://curiovault.site/blog/tom-holland-umbrella-lip-sync/',
  census: 'https://curiovault.site/blog/betty-white-snl-census/',
  trifle: 'https://curiovault.site/blog/rachel-green-thanksgiving-trifle/',
  rumor: 'https://curiovault.site/blog/brad-pitt-friends-rachel-green/',
  bill: 'https://curiovault.site/blog/jim-carrey-fire-marshal-bill/',
  alien: 'https://curiovault.site/blog/ryan-gosling-snl-alien-abduction/',
  quiz: 'https://curiovault.site/blog/friends-apartment-quiz-trivia/',
  break: 'https://curiovault.site/blog/friends-ross-rachel-on-a-break/',
  mondler: 'https://curiovault.site/blog/monica-chandler-love-story/',
  pivot: 'https://curiovault.site/blog/friends-ross-pivot-couch-scene/',
  nicole: 'https://curiovault.site/blog/nicole-kidman-jimmy-fallon-date/',
  shaq: 'https://curiovault.site/blog/shaquille-oneal-hot-ones/',
  cowbell: 'https://curiovault.site/blog/will-ferrell-more-cowbell-snl/',
  kevinhart: 'https://curiovault.site/blog/kevin-hart-hot-ones/',
  niceguys: 'https://curiovault.site/blog/ryan-gosling-russell-crowe-graham-norton/',
};

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const host = url.hostname.toLowerCase();

  // Instant 301 short-link redirect: https://<subdomain>/r/<slug> -> https://curiovault.site/blog/...
  const mShort = url.pathname.match(/^\/r\/([a-z0-9_-]+)\/?$/i);
  if (mShort) {
    const dest = SHORT_REDIRECTS[mShort[1].toLowerCase()];
    if (dest) {
      return Response.redirect(dest, 301);
    }
  }

  const response = await context.next();

  // Keep primary root domain untouched
  if (
    host === 'curiovault.site' ||
    host === 'www.curiovault.site' ||
    host === 'localhost' ||
    host === '127.0.0.1'
  ) {
    return response;
  }

  const newHeaders = new Headers(response.headers);
  newHeaders.set('X-Robots-Tag', 'noindex, nofollow');

  const contentType = newHeaders.get('content-type') || '';
  if (!contentType.includes('text/html')) {
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers: newHeaders,
    });
  }

  const origin = `${url.protocol}//${host}`;
  const rewriteToCurrentHost = (value) => {
    if (!value) return value;
    return value.replace(/^https?:\/\/(www\.)?curiovault\.site/i, origin);
  };

  const rewriter = new HTMLRewriter()
    .on(
      'meta[property="og:url"], meta[property="og:image"], meta[name="twitter:url"], meta[name="twitter:image"]',
      {
        element(el) {
          const content = el.getAttribute('content');
          if (content) {
            el.setAttribute('content', rewriteToCurrentHost(content));
          }
        },
      }
    )
    .on('link[rel="canonical"], link[rel="alternate"]', {
      element(el) {
        const href = el.getAttribute('href');
        if (href) {
          el.setAttribute('href', rewriteToCurrentHost(href));
        }
      },
    })
    .on('head', {
      element(el) {
        el.prepend('<meta name="robots" content="noindex, nofollow" />', {
          html: true,
        });
      },
    });

  return rewriter.transform(
    new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers: newHeaders,
    })
  );
}
