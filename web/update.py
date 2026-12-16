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
# Prayer times bundle (web/q0.txt .. q1.txt)
QQ = ['44baa08d2cf2', 'ca7857ee6033']
if os.path.exists('web/q0.txt'):
    b = ''
    for j, h in enumerate(QQ):
        c = ''.join(open('web/q%d.txt' % j).read().split())
        if hashlib.sha256(c.encode()).hexdigest()[:12] != h:
            raise SystemExit('web/q%d.txt is incomplete' % j)
        b += c
    tarfile.open(fileobj=io.BytesIO(lzma.decompress(base64.b64decode(b)))).extractall('.')
# Quran bundle (web/r0.txt)
RR = ['dca0ad64f82a']
if os.path.exists('web/r0.txt'):
    b = ''
    for j, h in enumerate(RR):
        c = ''.join(open('web/r%d.txt' % j).read().split())
        if hashlib.sha256(c.encode()).hexdigest()[:12] != h:
            raise SystemExit('web/r%d.txt is incomplete' % j)
        b += c
    tarfile.open(fileobj=io.BytesIO(lzma.decompress(base64.b64decode(b)))).extractall('.')
# Roza, Asmaul Husna, Zakat, Islamic events bundle (web/s0.txt)
SS = ['880cdf98e655']
if os.path.exists('web/s0.txt'):
    b = ''
    for j, h in enumerate(SS):
        c = ''.join(open('web/s%d.txt' % j).read().split())
        if hashlib.sha256(c.encode()).hexdigest()[:12] != h:
            raise SystemExit('web/s%d.txt is incomplete' % j)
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
chk('web/prayer.html', '02d8b8730d5a8427')
chk('web/quran.html', '4168f7ee46b84aeb')
chk('web/more.html', '93f8b592ef98033a')
if 'id="hub"' not in s:
    add = ('<script>' + chr(10) + open('web/translit.js', encoding='utf-8').read() + chr(10)
           + open('web/content.js', encoding='utf-8').read() + chr(10)
           + ''.join(open('web/lang-' + l + '.js', encoding='utf-8').read() + chr(10) for l in ['en', 'hi', 'ur', 'id', 'ar'])
           + open('web/i18n.js', encoding='utf-8').read() + '</script>' + chr(10)
           + open('web/upd.html', encoding='utf-8').read()
           + open('web/hajj.html', encoding='utf-8').read().replace(',k==="places_madinah")}', ',0)}').replace('T(secOf("safety").sub):"",1)', 'T(secOf("safety").sub):"",0)')
           + '<script>(function(){var V=["hub","tasbih","qibla","hajj"];function z(){var f=parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--fs"))||19;var k=Math.round(f/19*100)/100;V.forEach(function(i){var e=document.getElementById(i);if(e){e.style.setProperty("--fs","19px");e.style.zoom=k}})}["fm","fp"].forEach(function(i){var b=document.getElementById(i);if(b)b.addEventListener("click",function(){setTimeout(z,0)})});z()})();</script>'
           + open('web/prayer.html', encoding='utf-8').read() + open('web/quran.html', encoding='utf-8').read() + open('web/more.html', encoding='utf-8').read()
           + open('web/dl.html', encoding='utf-8').read())
    i = s.rfind('</body>')
    s = s[:i] + add + s[i:]
    # own-drawn praying icon for the Salah Surahs & Duas tile
    k = s.find('["salah",\'<svg')
    if k > 0:
        e = s.find('</svg>', k) + 6
        s = s[:k] + '["salah",\'' + '<svg viewBox="0 0 64 64" class="full"><defs><linearGradient id="pg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3b43"/><stop offset="1" stop-color="#1e1f24"/></linearGradient></defs><path d="M13 51V27a19 19 0 0 1 38 0v24z" fill="url(#pg1)"/><path d="M28.6 9.2a4.6 4.6 0 1 0 6.2 5.8 3.8 3.8 0 1 1-6.2-5.8z" fill="#c9a24a"/><path d="M37.5 8.2l.7 1.5 1.6.3-1.2 1.1.3 1.6-1.4-.8-1.4.8.3-1.6-1.2-1.1 1.6-.3z" fill="#e3c47a"/><circle cx="28" cy="26.4" r="3.7" fill="#fff"/><path d="M24.6 31.2c-3.4 1.6-4.6 5.8-4.2 11.2l-.8 7.2h18.2c.3-3.4-1.6-5-4.6-5.2l-5.4-.5.2-5.2 3-1.2c.6-3.8-2.6-6.6-6.4-6.3z" fill="#fff"/><path d="M27.4 35.4l3.6 3.2 3.8-6.2" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M33.4 32.6c.2-2.4 1.2-4 2.6-4.4.8 1.4.4 3.6-.9 5.4z" fill="#fff"/><path d="M5 59h54l-5-8.5H10z" fill="#d9a52e"/><path d="M11.5 57h41l-3-5H14.5z" fill="none" stroke="#fbe7b0" stroke-width=".9"/></svg>' + s[e:]
        i = s.rfind('</body>')
        s = s[:i] + '<style>.tile[data-h=salah] i{background:linear-gradient(150deg,#fff8ec,#ffe6c2);box-shadow:0 8px 18px -8px #c98a2a,inset 0 1px 0 #fff}</style>' + s[i:]
    # new premium logo inside the app
    lg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2d34"/><stop offset="1" stop-color="#17181c"/></linearGradient></defs><rect width="100" height="100" rx="22" fill="url(#lg)"/><rect x="3" y="3" width="94" height="94" rx="19" fill="none" stroke="#f2c14e" stroke-opacity=".35"/><g><path d="M30 80 V45 A20 20 0 0 1 70 45 V80" fill="none" stroke="#f2c14e" stroke-width="3.6" stroke-linecap="round"/><circle cx="50" cy="55" r="12" fill="#f2c14e"/><circle cx="55.5" cy="50.5" r="10.2" fill="#212227"/><path d="M60 64 l1.4 3 3 1.4 -3 1.4 -1.4 3 -1.4 -3 -3 -1.4 3 -1.4z" fill="#fbe7b0"/><circle cx="38" cy="86" r="1.6" fill="#f2c14e"/><circle cx="44" cy="87.6" r="1.6" fill="#f2c14e"/><circle cx="50" cy="88.2" r="1.6" fill="#f2c14e"/><circle cx="56" cy="87.6" r="1.6" fill="#f2c14e"/><circle cx="62" cy="86" r="1.6" fill="#f2c14e"/></g></svg>'
    s = re.sub(r'(<img class="logo"[^>]*?src=")data:image/png;base64,[^"]+', lambda m: m.group(1) + 'data:image/svg+xml;base64,' + base64.b64encode(lg.encode()).decode(), s)
    i = s.rfind('</body>')
    s = s[:i] + '<style>.tile i{background:linear-gradient(145deg,#f6d27a,#d9a52e)!important;color:#1d1e22!important;box-shadow:0 8px 18px -8px #b8861f,inset 0 1px 0 #fff8!important}.tile[data-h=rules] i,.tile[data-h=salah] i,.tile.hjt i{background:linear-gradient(150deg,#fffaf0,#ffe9c4)!important}.tile::after{background:radial-gradient(circle,#f2c14e 0,transparent 70%)!important}.tile.hjt{background:linear-gradient(120deg,#f6d27a,#dca33a)!important;color:#1d1e22!important;border:0!important}.tile.hjt *{color:#1d1e22!important}.hero{border:1px solid #f2c14e40}.hjhero{background:linear-gradient(150deg,#2c2d34,#17181c)!important;border:1px solid #f2c14e40;box-shadow:0 14px 30px -16px #000!important}.hjhero p{color:#f6d27a!important}.hjc i{background:linear-gradient(145deg,#f6d27a,#d9a52e)!important;color:#1d1e22!important}.hjck input{accent-color:#d9a52e}</style>' + s[i:]
    # premium charcoal & gold theme
    C = {'0b2a5b': '1e1f24', '163d7d': '2c2d34', '14407f': '2c2d34', '0a2350': '18191d', '061a3a': '121316', '061229': '141518', '0c1f45': '222329', '132c5c': '2b2c33', '1c3566': '35363e', 'f2f5fa': 'f5f2ea', 'e6eefb': 'f2e8cc', 'eef3fb': 'f7f2e4', 'e4ecf9': 'f2e8cc', 'dbe4f3': 'e7dcc0', 'dfe6f1': 'e7dcc0', 'e4e9f2': 'ece5d3', 'c3d3ee': 'e3cf96', '0d1b33': '1d1e22', 'eaf1ff': 'f5f1e6', '5b6b86': '6b675d', '5b6b85': '6b675d', '9fb2d4': 'aaa597', '4f9dff': 'f2c14e', '9cc8ff': 'f2c14e', '9cc3ff': 'f6d27a', 'cfe0ff': 'fbe7b0', '7fbdf0': 'f6d27a', '1d4f9c': '2c2d34', '2f6fd0': 'd9a52e', '1f6fd0': 'd9a52e', '2a5aa8': '2c2d34', '1b5fd1': 'd9a52e', '3477bd': 'd9a52e', '8a5cd6': 'f6d27a', '4b2a91': 'd9a52e', 'ec6f8f': 'f6d27a', 'a63a5c': 'd9a52e'}
    s = re.sub('#(' + '|'.join(C) + ')', lambda m: '#' + C[m.group(1).lower()], s, flags=re.I)
    open(idx, 'w', encoding='utf-8').write(s)
J = P + '/app/src/main/java/com/dailydhikr/amaldua/'
shutil.copy('web/android/MainActivity.java', J + 'MainActivity.java')
shutil.copy('web/android/AudioService.java', J + 'AudioService.java')
shutil.copy('web/android/AndroidManifest.xml', P + '/app/src/main/AndroidManifest.xml')
# premium launcher icon (adaptive, Android 8+) and charcoal status bar
R = P + '/app/src/main/res/'
os.makedirs(R + 'drawable', exist_ok=True)
os.makedirs(R + 'mipmap-anydpi-v26', exist_ok=True)
open(R + 'drawable/ic_fg.xml', 'w', encoding='utf-8').write('<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><group android:translateX="20" android:translateY="14" android:scaleX="0.68" android:scaleY="0.68"><path android:strokeColor="#F2C14E" android:strokeWidth="3.6" android:strokeLineCap="round" android:pathData="M30,80 V45 A20,20 0 0,1 70,45 V80"/><path android:fillColor="#F2C14E" android:pathData="M38,55 a12,12 0 1,0 24,0 a12,12 0 1,0 -24,0"/><path android:fillColor="#212227" android:pathData="M45.3,50.5 a10.2,10.2 0 1,0 20.4,0 a10.2,10.2 0 1,0 -20.4,0"/><path android:fillColor="#FBE7B0" android:pathData="M60,64 l1.4,3 3,1.4 -3,1.4 -1.4,3 -1.4,-3 -3,-1.4 3,-1.4z"/><path android:fillColor="#F2C14E" android:pathData="M36.4,86 a1.6,1.6 0 1,0 3.2,0 a1.6,1.6 0 1,0 -3.2,0"/><path android:fillColor="#F2C14E" android:pathData="M42.4,87.6 a1.6,1.6 0 1,0 3.2,0 a1.6,1.6 0 1,0 -3.2,0"/><path android:fillColor="#F2C14E" android:pathData="M48.4,88.2 a1.6,1.6 0 1,0 3.2,0 a1.6,1.6 0 1,0 -3.2,0"/><path android:fillColor="#F2C14E" android:pathData="M54.4,87.6 a1.6,1.6 0 1,0 3.2,0 a1.6,1.6 0 1,0 -3.2,0"/><path android:fillColor="#F2C14E" android:pathData="M60.4,86 a1.6,1.6 0 1,0 3.2,0 a1.6,1.6 0 1,0 -3.2,0"/></group></vector>')
open(R + 'values/ic_colors.xml', 'w', encoding='utf-8').write('<resources><color name="ic_bg">#212227</color></resources>')
for n in ['ic_launcher', 'ic_launcher_round']:
    open(R + 'mipmap-anydpi-v26/' + n + '.xml', 'w', encoding='utf-8').write('<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_bg"/><foreground android:drawable="@drawable/ic_fg"/></adaptive-icon>')
th = open(R + 'values/themes.xml', encoding='utf-8').read().replace('#0B2A5B', '#1E1F24').replace('#4F9DFF', '#F2C14E')
open(R + 'values/themes.xml', 'w', encoding='utf-8').write(th)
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
