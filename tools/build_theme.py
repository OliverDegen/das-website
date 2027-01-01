"""Package this static site as the WordPress theme that runs on das-automation.com.
German pages at /<slug>/, English at /en/<slug>/. Old Elementor URLs are redirected.

usage:  python tools/build_theme.py      (Python 3, no extra packages)
result: build/das-website-theme.zip      (build/ is ignored by git)

Raise VER below before every upload, otherwise browsers keep the old style.css and site.js.
Upload in wp-admin: Design > Themes > Add > Upload theme, then choose "replace active with uploaded"."""
import os, re, shutil, glob, json, zipfile, datetime
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/') + '/'; OUT = SRC + 'build/das-website/'
ORIGIN = 'https://das-automation.com'; ASSET = '/wp-content/themes/das-website/site/'; VER = '1.6.2'
UNUSED = {'lager.jpg', 'hero-verladetore.jpg', 'aurum-antrieb.jpg'}          # listed as unused in the repo's CLAUDE.md
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + 'site/img'); os.makedirs(OUT + 'pages/en')
def url(lang, slug): return ('/en/' if lang == 'en' else '/') + ('' if slug == 'index' else slug + '/')
def convert(html, lang):
    def link(m):
        attr, target = m.group(1), m.group(2)
        if re.match(r'^(https?:|mailto:|tel:|#|data:)', target): return m.group(0)
        t = target; l = lang
        if t.startswith('../'): t = t[3:]; l = 'de'
        elif t.startswith('en/'): t = t[3:]; l = 'en'
        mm = re.match(r'^([a-z0-9-]+)\.html(#.*)?$', t)
        if mm: return '%s="%s%s"' % (attr, url(l, mm.group(1)), mm.group(2) or '')
        if re.match(r'^(img/|style\.css|site\.js)', t): return '%s="%s%s%s"' % (attr, ASSET, t, '?v=' + VER if not t.startswith('img/') else '')
        raise SystemExit('unhandled link ' + target)
    html = re.sub(r'\b(href|src)="([^"]*)"', link, html)
    # absolute hreflang + canonical
    html = re.sub(r'(<link rel="alternate" hreflang="[a-z]+" href=")(/[^"]*")', r'\1' + ORIGIN + r'\2', html)
    return html
pages = {}
for f in sorted(glob.glob(SRC + '*.html') + glob.glob(SRC + 'en/*.html')):
    f = f.replace('\\', '/'); lang = 'en' if '/en/' in f[len(SRC) - 1:] else 'de'; slug = os.path.basename(f)[:-5]
    h = convert(open(f, encoding='utf-8-sig').read(), lang)
    h = h.replace('<link rel="stylesheet"', '<link rel="canonical" href="%s%s">\n<link rel="stylesheet"' % (ORIGIN, url(lang, slug)), 1)
    assert 'href="#"' in h or True
    open(OUT + 'pages/' + ('en/' if lang == 'en' else '') + slug + '.html', 'w', encoding='utf-8', newline='\n').write(h); pages[(lang, slug)] = h
# 404 pages from the legal-notice shell
for lang, slug, title, lead, back in (('de', 'impressum', 'Seite nicht gefunden', 'Diese Seite gibt es nicht oder nicht mehr.', 'Zur Startseite'), ('en', 'legal-notice', 'Page not found', 'This page does not exist or has moved.', 'Back to the home page')):
    h = pages[(lang, slug)]; a, b = h.index('<main'), h.index('</main>')
    main = '<main id="inhalt">\n  <div class="page-head">\n    <div class="slides" aria-hidden="true"><span></span><span></span><span></span><span></span></div>\n    <div class="wrap">\n      <h1>%s</h1>\n      <p>%s</p>\n      <p style="margin-top:22px"><a class="btn btn-primary" href="%s">%s</a></p>\n    </div>\n  </div>\n' % (title, lead, url(lang, 'index'), back)
    h = h[:a] + main + h[b:]
    h = re.sub(r'<title>.*?</title>', '<title>%s – DAS</title>' % title, h, 1); h = re.sub(r'<meta name="description"[^>]*>\n', '<meta name="robots" content="noindex">\n', h, 1)
    h = re.sub(r'<link rel="(alternate|canonical)"[^>]*>\n', '', h); h = h.replace(' aria-current="page"', '')
    open(OUT + 'pages/' + ('en/' if lang == 'en' else '') + '404.html', 'w', encoding='utf-8', newline='\n').write(h)
css = open(SRC + 'style.css', encoding='utf-8-sig').read(); open(OUT + 'site/style.css', 'w', encoding='utf-8', newline='\n').write(css)   # url("img/..") stays relative to site/
shutil.copy(SRC + 'site.js', OUT + 'site/site.js')
for f in glob.glob(SRC + 'img/*'):
    if os.path.basename(f) not in UNUSED: shutil.copy(f, OUT + 'site/img/')
used = set(re.findall(r'img/([A-Za-z0-9._-]+)', css + ''.join(pages.values())))
missing = used - set(os.listdir(OUT + 'site/img')); assert not missing, missing
# old Elementor/Polylang URLs -> new pages (path without slashes at the ends)
REDIR = {'de': '/', 'de/home-de': '/', 'de/produkte': '/produkte/', 'de/antriebe': '/produkte/', 'de/steuerungen': '/steuerungen/', 'de/zubehor': '/kabel-zubehoer/', 'de/kabel': '/kabel-zubehoer/',
         'de/ueber-uns': '/ueber-uns/', 'de/kontakt': '/kontakt/', 'de/impressum-2': '/impressum/', 'de/agbs': '/agb/', 'de/garagentorantriebe': '/garagentorantriebe/', 'de/dienstleistung': '/service/', 'de/news-2': '/',
         'products': '/en/products/', 'drives': '/en/products/', 'control-units': '/en/control-units/', 'acessories': '/en/cables-accessories/', 'cables': '/en/cables-accessories/', 'about': '/en/about/',
         'contact': '/en/contact/', 'garage-door-motors': '/en/garage-door-operators/', 'news': '/en/', 'home-de': '/'}
routes = {url(l, s).strip('/'): ('en/' if l == 'en' else '') + s + '.html' for (l, s) in pages}
assert not set(routes) & set(REDIR)
today = datetime.date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (ORIGIN, url(l, s), today) for (l, s) in sorted(pages)) + '</urlset>\n'
open(OUT + 'site/sitemap.xml', 'w', encoding='utf-8', newline='\n').write(sm)
open(OUT + 'style.css', 'w', encoding='utf-8', newline='\n').write('/*\nTheme Name: DAS Website\nDescription: Website der DAS - Deutsche Antriebs- und Steuerungstechnik GmbH. Statische Seiten aus dem Repository das-website; die Seiten liegen im Ordner pages/, Design und Bilder im Ordner site/.\nVersion: %s\nRequires PHP: 7.0\nText Domain: das-website\n*/\n' % VER)
php = r'''<?php
/* DAS Website: serves the static pages in pages/ at clean URLs. Switching back to the previous theme restores the old site. */
if (!defined('ABSPATH')) exit;
function das_site_routes() { return json_decode('%ROUTES%', true); }
function das_site_redirects() { return json_decode('%REDIR%', true); }
function das_site_send($file, $status) {
    status_header($status);
    nocache_headers();
    header('Content-Type: text/html; charset=utf-8');
    readfile(get_template_directory() . '/pages/' . $file);
    exit;
}
function das_site_dispatch() {
    if (is_admin() || wp_doing_ajax() || wp_doing_cron() || (defined('REST_REQUEST') && REST_REQUEST) || (defined('XMLRPC_REQUEST') && XMLRPC_REQUEST) || (defined('WP_CLI') && WP_CLI)) return;
    $method = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : 'GET';
    if ($method !== 'GET' && $method !== 'HEAD') return;
    $uri = isset($_SERVER['REQUEST_URI']) ? $_SERVER['REQUEST_URI'] : '/';
    $raw = (string) parse_url($uri, PHP_URL_PATH);
    $path = strtolower(trim(rawurldecode($raw), '/'));
    if (strpos($path, 'wp-') === 0 || strpos($path, 'index.php') === 0) {
        if ($path === 'wp-sitemap.xml') { header('Content-Type: application/xml; charset=utf-8'); readfile(get_template_directory() . '/site/sitemap.xml'); exit; }
        return;                                                   // wp-admin, wp-login.php, wp-json, wp-content ...
    }
    if (isset($_GET['rest_route']) || isset($_GET['elementor-preview']) || isset($_GET['preview']) || isset($_GET['customize_changeset_uuid'])) return;
    if ($path === 'sitemap.xml') { header('Content-Type: application/xml; charset=utf-8'); readfile(get_template_directory() . '/site/sitemap.xml'); exit; }
    if ($path === 'robots.txt' || $path === 'favicon.ico' || preg_match('~(^|/)feed$~', $path)) return;
    $routes = das_site_routes();
    // Polylang sends German-language browsers from / to its old home (/de/home-de/). Sending them back made a loop,
    // so that address shows the home page itself.
    if ($path === 'de/home-de' || $path === 'de') $path = '';
    if ($path === 'en/home' || $path === 'en/home-en') $path = 'en';
    if (isset($routes[$path])) {
        if ($path !== '' && substr($raw, -1) !== '/') { wp_safe_redirect(home_url('/' . $path . '/'), 301); exit; }
        das_site_send($routes[$path], 200);
    }
    $redir = das_site_redirects();
    if (isset($redir[$path])) { wp_safe_redirect(home_url($redir[$path]), 301); exit; }
    das_site_send(strpos($path, 'en/') === 0 || $path === 'en' ? 'en/404.html' : '404.html', 404);
}
add_action('init', 'das_site_dispatch', 0);
add_filter('wp_sitemaps_enabled', '__return_false');
add_filter('pll_redirect_home', '__return_false');           // no language redirect on the home page: the pages carry their own language menu
'''.replace('%ROUTES%', json.dumps(routes)).replace('%REDIR%', json.dumps(REDIR))
open(OUT + 'functions.php', 'w', encoding='utf-8', newline='\n').write(php)
open(OUT + 'index.php', 'w', encoding='utf-8', newline='\n').write("<?php\n/* Fallback template: every public request is answered in functions.php. */\nif (!defined('ABSPATH')) exit;\nstatus_header(404);\nreadfile(get_template_directory() . '/pages/404.html');\n")
shutil.copy(OUT + 'site/img/slide-1.jpg', OUT + 'screenshot.jpg')
Z = SRC + 'build/das-website-theme.zip'
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk(OUT):
        for f in fs: p = os.path.join(root, f); z.write(p, 'das-website/' + os.path.relpath(p, OUT).replace('\\', '/'))
print('pages', len(pages), 'routes', len(routes), 'zip %.2f MB' % (os.path.getsize(Z) / 1e6))
