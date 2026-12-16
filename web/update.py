# Applies the latest app update to the project before the website and APK are built
import os, re, shutil
P = 'DailyDhikrAmalDua'
idx = P + '/app/src/main/assets/index.html'
s = open(idx, encoding='utf-8').read()
# stop the build if a file was not saved completely
import hashlib, base64, lzma, tarfile, io
# unpack the compressed update bundle (web/p0.txt .. p8.txt)
PH = ['2d55e6f4c6fe', 'd1bc5338a979', '6cc3b338c1b0', '694234525fb6', '0cff98bfb4fc', 'edcc728b4919', 'bb5bd1bbc6e2', '43f4a4d60435', '8dcefe8c8b88']
if os.path.exists('web/p0.txt'):
    b = ''
    for j, h in enumerate(PH):
        c = ''.join(open('web/p%d.txt' % j).read().split())
        if hashlib.sha256(c.encode()).hexdigest()[:12] != h:
            raise SystemExit('web/p%d.txt is incomplete' % j)
        b += c
    tarfile.open(fileobj=io.BytesIO(lzma.decompress(base64.b64decode(b)))).extractall('.')
# Hajj & Umrah guide bundle (web/h0.txt .. h2.txt)
HH = ['0e3bc5672a16', 'a12e9fe657fd', 'c68bf9d5b89d']
if os.path.exists('web/h0.txt'):
    b = ''
    for j, h in enumerate(HH):
        c = ''.join(open('web/h%d.txt' % j).read().split())
        if hashlib.sha256(c.encode()).hexdigest()[:12] != h:
            raise SystemExit('web/h%d.txt is incomplete' % j)
        b += c
    tarfile.open(fileobj=io.BytesIO(lzma.decompress(base64.b64decode(b)))).extractall('.')
def chk(f, want):
    t = open(f, encoding='utf-8').read().replace(chr(13), '').strip()
    got = hashlib.sha256(t.encode()).hexdigest()[:16]
    if got != want:
        raise SystemExit(f + ' is incomplete: ' + got)
chk('web/translit.js', 'd0448c1645ac8acf')
chk('web/content.js', 'deba0d4e317cd597')
chk('web/i18n.js', 'e87805bb408f67a7')
chk('web/lang-en.js', '09b0ad9aa925ebdc')
chk('web/lang-hi.js', '8a3d89ac7c7ba04f')
chk('web/lang-ur.js', 'dbae3b7f0a7dac7a')
chk('web/lang-id.js', '91401e2efe16b67b')
chk('web/lang-ar.js', 'b93f130a60f3f1bc')
chk('web/upd.html', 'ad9afafccb21db54')
chk('web/hajj.html', '1f0fc3be4b1932fa')
if 'id="hub"' not in s:
    add = ('<script>' + chr(10) + open('web/translit.js', encoding='utf-8').read() + chr(10)
           + open('web/content.js', encoding='utf-8').read() + chr(10)
           + ''.join(open('web/lang-' + l + '.js', encoding='utf-8').read() + chr(10) for l in ['en', 'hi', 'ur', 'id', 'ar'])
           + open('web/i18n.js', encoding='utf-8').read() + '</script>' + chr(10)
           + open('web/upd.html', encoding='utf-8').read()
           + open('web/hajj.html', encoding='utf-8').read().replace(',k==="places_madinah")}', ',0)}').replace('T(secOf("safety").sub):"",1)', 'T(secOf("safety").sub):"",0)')
           + '<script>(function(){var V=["hub","tasbih","qibla","hajj"];function z(){var f=parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--fs"))||19;var k=Math.round(f/19*100)/100;V.forEach(function(i){var e=document.getElementById(i);if(e){e.style.setProperty("--fs","19px");e.style.zoom=k}})}["fm","fp"].forEach(function(i){var b=document.getElementById(i);if(b)b.addEventListener("click",function(){setTimeout(z,0)})});z()})();</script>'
           + open('web/dl.html', encoding='utf-8').read())
    i = s.rfind('</body>')
    s = s[:i] + add + s[i:]
    # own-drawn praying icon for the Salah Surahs & Duas tile
    k = s.find('["salah",\'<svg')
    if k > 0:
        e = s.find('</svg>', k) + 6
        s = s[:k] + '["salah",\'' + '<svg viewBox="0 0 64 64" class="full"><defs><linearGradient id="pg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f7a5c"/><stop offset="1" stop-color="#0f4a3a"/></linearGradient></defs><path d="M13 51V27a19 19 0 0 1 38 0v24z" fill="url(#pg1)"/><path d="M28.6 9.2a4.6 4.6 0 1 0 6.2 5.8 3.8 3.8 0 1 1-6.2-5.8z" fill="#c9a24a"/><path d="M37.5 8.2l.7 1.5 1.6.3-1.2 1.1.3 1.6-1.4-.8-1.4.8.3-1.6-1.2-1.1 1.6-.3z" fill="#e3c47a"/><circle cx="28" cy="26.4" r="3.7" fill="#fff"/><path d="M24.6 31.2c-3.4 1.6-4.6 5.8-4.2 11.2l-.8 7.2h18.2c.3-3.4-1.6-5-4.6-5.2l-5.4-.5.2-5.2 3-1.2c.6-3.8-2.6-6.6-6.4-6.3z" fill="#fff"/><path d="M27.4 35.4l3.6 3.2 3.8-6.2" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M33.4 32.6c.2-2.4 1.2-4 2.6-4.4.8 1.4.4 3.6-.9 5.4z" fill="#fff"/><path d="M5 59h54l-5-8.5H10z" fill="#2a8aa8"/><path d="M11.5 57h41l-3-5H14.5z" fill="none" stroke="#9fd6e6" stroke-width=".9"/></svg>' + s[e:]
        i = s.rfind('</body>')
        s = s[:i] + '<style>.tile[data-h=salah] i{background:linear-gradient(150deg,#fff8ec,#ffe6c2);box-shadow:0 8px 18px -8px #c98a2a,inset 0 1px 0 #fff}</style>' + s[i:]
    # Makkah, Madinah & Al-Quds colour tones (green dome, Kaaba gold, Haram marble, Jerusalem stone & tiles)
    C = {'0b2a5b': '0f4a3a', '163d7d': '1b6b52', '14407f': '1b6b52', '0a2350': '0c3b2e', '061a3a': '08261d', '061229': '0b1210', '0c1f45': '15201c', '132c5c': '1c2e27', '1c3566': '2a3d34', 'f2f5fa': 'f7f3ea', 'e6eefb': 'efe7d4', 'eef3fb': 'f5efe2', 'e4ecf9': 'efe7d4', 'dbe4f3': 'e6dac0', 'dfe6f1': 'e6dac0', 'e4e9f2': 'ebe3d2', 'c3d3ee': 'dccb9f', '0d1b33': '1a221e', 'eaf1ff': 'f4eee2', '5b6b86': '5f6a63', '5b6b85': '5f6a63', '9fb2d4': 'b4ad9c', '4f9dff': 'c9a24a', '9cc8ff': 'e3c47a', '9cc3ff': 'e3c47a', 'cfe0ff': 'f3e3b8', '7fbdf0': 'e3c47a', '1d4f9c': '1e6f8c', '2f6fd0': '2a8aa8', '1f6fd0': '2a8aa8', '2a5aa8': '1e6f8c', '1b5fd1': '2a8aa8', '3477bd': '2a8aa8', '8a5cd6': '2c6a9a', '4b2a91': '1b3f63', 'ec6f8f': '3b403d', 'a63a5c': '111513'}
    s = re.sub('#(' + '|'.join(C) + ')', lambda m: '#' + C[m.group(1).lower()], s, flags=re.I)
    open(idx, 'w', encoding='utf-8').write(s)
J = P + '/app/src/main/java/com/dailydhikr/amaldua/'
shutil.copy('web/android/MainActivity.java', J + 'MainActivity.java')
shutil.copy('web/android/AudioService.java', J + 'AudioService.java')
shutil.copy('web/android/AndroidManifest.xml', P + '/app/src/main/AndroidManifest.xml')
g = P + '/app/build.gradle'
b = open(g, encoding='utf-8').read()
run = int(os.environ.get('DD_BUILD', '0'))
b = re.sub(r'versionCode \d+', 'versionCode ' + str(100 + run), b)
b = re.sub(r'versionName "[^"]*"', 'versionName "1.2.' + str(run) + '"', b)
# fixed signing key (from GitHub secrets) so every update installs over the old app
b += '''
android {
    signingConfigs {
        dd {
            def ks = System.getenv("DD_KEYSTORE_FILE")
            if (ks) {
                storeFile file(ks)
                storePassword System.getenv("DD_KEY_PASS")
                keyAlias "upload"
                keyPassword System.getenv("DD_KEY_PASS")
            }
        }
    }
    buildTypes {
        release {
            if (System.getenv("DD_KEYSTORE_FILE")) signingConfig signingConfigs.dd
        }
    }
    lint {
        checkReleaseBuilds false
        abortOnError false
    }
}
'''
open(g, 'w', encoding='utf-8').write(b)
shutil.copy('web/privacy.html', P + '/app/src/main/assets/privacy.html')
os.makedirs('site', exist_ok=True)
shutil.copy('web/privacy.html', 'site/privacy.html')
print('update applied')
