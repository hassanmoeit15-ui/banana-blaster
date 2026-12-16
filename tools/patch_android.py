#!/usr/bin/env python3
"""Run after `npx cap add android`: landscape, fullscreen/immersive, keep-screen-on, custom icons."""
import glob, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'android', 'app', 'src', 'main')
if not os.path.isdir(A):
    sys.exit('android/ not found - run: npx cap add android')

# 1) force landscape
mf = os.path.join(A, 'AndroidManifest.xml')
t = open(mf, encoding='utf-8').read()
if 'screenOrientation' not in t:
    t = t.replace('<activity', '<activity\n            android:screenOrientation="sensorLandscape"', 1)
    open(mf, 'w', encoding='utf-8').write(t)
    print('manifest: landscape set')

# 2) fullscreen theme + notch support
st = os.path.join(A, 'res', 'values', 'styles.xml')
if os.path.exists(st):
    t = open(st, encoding='utf-8').read()
    if 'windowFullscreen' not in t:
        t, n = re.subn(r'(<style name="AppTheme\.NoActionBar"[^>]*>)',
                       r'\1\n        <item name="android:windowFullscreen">true</item>\n'
                       r'        <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>', t, count=1)
        open(st, 'w', encoding='utf-8').write(t)
        print('styles: fullscreen', 'ok' if n else 'NOT PATCHED (style not found)')

# 3) immersive sticky + keep screen on
for f in glob.glob(os.path.join(A, 'java', '**', 'MainActivity.java'), recursive=True):
    pkg = re.search(r'^package\s+([\w.]+);', open(f, encoding='utf-8').read(), re.M).group(1)
    open(f, 'w', encoding='utf-8').write(f'''package {pkg};

import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    public void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        hideBars();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) hideBars();
    }}

    @SuppressWarnings("deprecation")
    private void hideBars() {{
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN);
    }}
}}
''')
    print('MainActivity: immersive mode')

# 4) launcher icons (remove adaptive-icon xml so the PNGs are used)
res = os.path.join(A, 'res')
src = os.path.join(ROOT, 'resources', 'android')
for d in glob.glob(os.path.join(src, 'mipmap-*')):
    dst = os.path.join(res, os.path.basename(d))
    os.makedirs(dst, exist_ok=True)
    for f in glob.glob(os.path.join(d, '*.png')):
        shutil.copy(f, dst)
for x in glob.glob(os.path.join(res, 'mipmap-anydpi-v26', 'ic_launcher*.xml')):
    os.remove(x)
print('icons: installed')
