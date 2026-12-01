/**
 * Cloudflare Pages Edge Middleware
 * Automatically isolates any satellite subdomain (e.g. tv.curiovault.site, story.curiovault.site)
 * or mirror domain from the primary root domain (curiovault.site):
 * 1. Rewrites OpenGraph/Twitter/Canonical metadata URLs to match the active hostname so Facebook
 *    treats the subdomain independently without attributing links back to curiovault.site.
 * 2. Adds X-Robots-Tag + meta robots noindex/nofollow on non-primary hosts so Google SEO stays
 *    100% consolidated on curiovault.site with zero duplicate content penalty.
 */
export async function onRequest(context) {
  const response = await context.next();
  const url = new URL(context.request.url);
  const host = url.hostname.toLowerCase();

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
