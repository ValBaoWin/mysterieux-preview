// Google Analytics 4 for Mystérieux.
// Set GA_ID to the shop's Measurement ID (looks like G-ABC123XYZ), or run:
//   python3 launch.py --domain https://example.com --ga G-ABC123XYZ
// While GA_ID is the placeholder, nothing loads and nothing is tracked.
const GA_ID = 'G-XXXXXXXXXX';

(function () {
  const enabled = /^G-[A-Z0-9]+$/.test(GA_ID) && GA_ID !== 'G-XXXXXXXXXX';
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };

  // Safe helper the rest of the site calls: does nothing until GA is configured.
  // Returns true when the event was sent.
  window.track = function (name, params) {
    if (enabled) gtag('event', name, params || {});
    return enabled;
  };
  if (!enabled) return;

  const s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
  document.head.appendChild(s);
  gtag('js', new Date());
  gtag('config', GA_ID);

  // Outbound clicks that matter to the shop. GA reads ?utm_source=... links on its own,
  // so QR codes and Instagram links tagged with UTM parameters show up as their own sources.
  document.addEventListener('click', function (e) {
    const a = e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href');
    const label = a.textContent.replace(/\s+/g, ' ').trim();

    if (href.includes('getsquire.com/booking')) {
      const m = label.match(/^Book with (.+)$/i);
      track('book_click', {
        barber: m && !/anyone/i.test(m[1]) ? m[1] : 'any',
        link_text: label,
        page_section: a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : ((a.closest('section') || {}).id || 'page'),
        transport_type: 'beacon',
      });
    } else if (href.startsWith('tel:')) {
      track('call_click', { transport_type: 'beacon' });
    } else if (href.includes('maps.google')) {
      track('directions_click', { transport_type: 'beacon' });
    } else if (href.includes('yelp.com') || href.includes('google.com/maps/search')) {
      track('reviews_click', { site: href.includes('yelp') ? 'yelp' : 'google', transport_type: 'beacon' });
    } else if (href.includes('instagram.com')) {
      track('instagram_click', { account: href.split('instagram.com/')[1].replace(/\/$/, ''), transport_type: 'beacon' });
    }
  });
})();
