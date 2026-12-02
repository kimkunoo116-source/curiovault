/**
 * Cloudflare Pages Edge Middleware
 * 1. Automatically isolates any satellite subdomain (tv., story., clips.curiovault.site)
 *    from curiovault.site (rewrites OG/Twitter/Canonical + injects X-Robots-Tag: noindex).
 * 2. Serves hostname-specific approved clean Non-Adult Adsterra units server-side
 *    (zero document.write issues, zero cross-domain ad rejections).
 */

const SUBDOMAIN_ADSTERRA_CONFIG = {
  'tv.curiovault.site': {
    scriptHost: 'bancadeltempoidea.org',
    banner320x50Key: '6710a1d9e02fbe04d22ccd6fde69ea6e',
    nativeKey: '48270fe7a2b18dfc6bf1b3bac9d9e99a',
    banner300x250Key: 'ae0ef1bb8145b0892b1427e62463b2c5',
  },
};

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

  let rewriter = new HTMLRewriter()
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

  // Apply hostname-specific clean Adsterra ad codes if configured for this subdomain
  const adCfg = SUBDOMAIN_ADSTERRA_CONFIG[host];
  if (adCfg) {
    let figureCount = 0;

    if (adCfg.banner320x50Key) {
      const html320 =
        `<script>atOptions={'key':'${adCfg.banner320x50Key}','format':'iframe','height':50,'width':320,'params':{}};</script>` +
        `<script data-cfasync="false" src="https://${adCfg.scriptHost}/22/${adCfg.banner320x50Key}"></script>`;

      rewriter = rewriter.on('#ad-slot-top-320x50', {
        element(el) {
          el.setInnerContent(html320, { html: true });
        },
      });
    }

    if (adCfg.nativeKey) {
      rewriter = rewriter.on('#adsterra-native-mid', {
        element(el) {
          el.setAttribute('data-ad-host', adCfg.scriptHost);
          el.setAttribute('data-ad-key', adCfg.nativeKey);
        },
      });
    }

    if (adCfg.banner300x250Key) {
      const html300 =
        `<div class="my-8 py-4 px-3 bg-[#0a0e17] border border-slate-800/80 rounded-xl flex flex-col items-center justify-center text-center">` +
        `<div class="text-[9px] uppercase tracking-wider text-slate-500 mb-2 font-semibold">Advertisement</div>` +
        `<div class="flex items-center justify-center min-h-[250px] w-full max-w-[300px] overflow-hidden">` +
        `<script>atOptions={'key':'${adCfg.banner300x250Key}','format':'iframe','height':250,'width':300,'params':{}};</script>` +
        `<script data-cfasync="false" src="https://${adCfg.scriptHost}/22/${adCfg.banner300x250Key}"></script>` +
        `</div></div>`;

      rewriter = rewriter.on('.prose-story figure', {
        element(el) {
          figureCount += 1;
          if (figureCount === 5) {
            el.after(html300, { html: true });
          }
        },
      });
    }
  }

  return rewriter.transform(
    new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers: newHeaders,
    })
  );
}
