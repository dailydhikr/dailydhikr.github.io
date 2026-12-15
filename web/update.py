# Applies the latest app update to the project before the website and APK are built
import os, re, shutil
P = 'DailyDhikrAmalDua'
idx = P + '/app/src/main/assets/index.html'
s = open(idx, encoding='utf-8').read()
# stop the build if a file was not saved completely
import hashlib
def chk(f, want):
    t = open(f, encoding='utf-8').read().replace(chr(13), '').strip()
    got = hashlib.sha256(t.encode()).hexdigest()[:16]
    if got != want:
        raise SystemExit(f + ' is incomplete: ' + got)
chk('web/translit.js', 'd0448c1645ac8acf')
chk('web/content.js', 'deba0d4e317cd597')
chk('web/upd.html', '74ce43180dd1aa3f')
if 'id="hub"' not in s:
    add = ('<script>' + chr(10) + open('web/translit.js', encoding='utf-8').read() + chr(10)
           + open('web/content.js', encoding='utf-8').read() + '</script>' + chr(10)
           + open('web/upd.html', encoding='utf-8').read())
    i = s.rfind('</body>')
    s = s[:i] + add + s[i:]
    open(idx, 'w', encoding='utf-8').write(s)
J = P + '/app/src/main/java/com/dailydhikr/amaldua/'
shutil.copy('web/android/MainActivity.java', J + 'MainActivity.java')
shutil.copy('web/android/AudioService.java', J + 'AudioService.java')
shutil.copy('web/android/AndroidManifest.xml', P + '/app/src/main/AndroidManifest.xml')
g = P + '/app/build.gradle'
b = open(g, encoding='utf-8').read()
b = re.sub(r'versionCode \d+', 'versionCode 3', b)
b = re.sub(r'versionName "[^"]*"', 'versionName "1.2"', b)
open(g, 'w', encoding='utf-8').write(b)
shutil.copy('web/privacy.html', P + '/app/src/main/assets/privacy.html')
os.makedirs('site', exist_ok=True)
shutil.copy('web/privacy.html', 'site/privacy.html')
print('update applied')
