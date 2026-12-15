# Applies the latest app update to the project before the website and APK are built
import os, re, shutil
P = 'DailyDhikrAmalDua'
idx = P + '/app/src/main/assets/index.html'
s = open(idx, encoding='utf-8').read()
if 'id="lgm"' not in s:
    s = s.replace('class="ar"', 'class="ar notranslate" translate="no"')
    i = s.rfind('</body>')
    s = s[:i] + open('web/upd.html', encoding='utf-8').read() + s[i:]
    open(idx, 'w', encoding='utf-8').write(s)
J = P + '/app/src/main/java/com/dailydhikr/amaldua/'
shutil.copy('web/android/MainActivity.java', J + 'MainActivity.java')
shutil.copy('web/android/AudioService.java', J + 'AudioService.java')
shutil.copy('web/android/AndroidManifest.xml', P + '/app/src/main/AndroidManifest.xml')
g = P + '/app/build.gradle'
t = open(g, encoding='utf-8').read()
t = re.sub(r'versionCode \d+', 'versionCode 2', t)
t = re.sub(r'versionName "[^"]*"', 'versionName "1.1"', t)
open(g, 'w', encoding='utf-8').write(t)
print('update applied')
