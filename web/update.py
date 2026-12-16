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
