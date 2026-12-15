# Turns the app page into an installable website (adds icons, home-screen button, offline support)
p = 'site/index.html'
s = open(p, encoding='utf-8').read()
if 'manifest.webmanifest' not in s:
    head = ('<link rel="manifest" href="manifest.webmanifest">'
            '<link rel="icon" type="image/png" href="icon-192.png">'
            '<link rel="apple-touch-icon" href="apple-touch-icon.png">'
            '<meta name="mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
            '<meta name="apple-mobile-web-app-title" content="Daily Dhikr">')
    s = s.replace('</head>', head + '</head>', 1)
    s = s.replace('</body>', open('web/install-a.html', encoding='utf-8').read() + open('web/install-b.html', encoding='utf-8').read() + '</body>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('website page ready')
