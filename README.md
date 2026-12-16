# 🍌 Banana Blaster v7.0

Top-down arcade shooter. One HTML5 file (`www/index.html`), plays in any browser and ships to Android as an APK with Capacitor.

## What's new in v7.0
**6 new enemies** (each one shows a "NEW:" tip the first time you meet it)
| Enemy | Behaviour |
|---|---|
| 🍄 Mushroom | Bursts into a ring of spores and leaves a slow-zone when killed |
| 🥔 Spud | Tank (9 HP), slow, rolls at you in a fast charge (it flashes before rolling) |
| 🍒 Cherry | Always spawns as a fast zig-zagging pair |
| 🫐 Blueberry | Sniper: red aim line, locks on, then fires a fast shot |
| 🧄 Garlic | Healer: heals nearby enemies (dashed green aura), keeps its distance |
| 🍋 Lemon | Kamikaze: arms a yellow blast circle, then explodes |

**5 new bosses + 5 new campaign levels (now 15 levels)**
| Level | Boss | Signature attacks |
|---|---|---|
| 11 Mushroom Grove | Mushroom Monarch | Spore rain (delayed blast zones), summons mushrooms |
| 12 Potato Fortress | Spud Golem | Rolling slam with shockwave ring, summons spuds |
| 13 Berry Meadow | Berry Queen | Double-arm bullet spiral, keeps distance, summons cherries |
| 14 Lemon Lagoon | Citrus Shogun | Tracking blast zones and dash + fan volleys, summons lemons |
| 15 The Blender | **DR. BLENDER** (final) | Cycles through all the new attacks + dash/teleport patterns, extra ring in phase 2 |

Also: new enemies join Endless mode as waves climb, older levels got new enemies mixed in, 5 new level themes, immersive fullscreen + landscape lock + keep-screen-on in the APK, new app icon.

## Controls
Touch: left side = move, right side drag = aim + auto-shoot, double-tap left = dash, tap ULT.
PC: WASD move, mouse aim + hold click, Shift dash, Q ultimate, P pause.

## Put it on GitHub
```bash
cd banana-blaster
git init
git add .
git commit -m "Banana Blaster v7.0"
git branch -M main
git remote add origin https://github.com/YOUR_NAME/banana-blaster.git
git push -u origin main
```
(Create the empty repo on github.com first. Make sure the hidden `.github` folder is pushed - that is what builds the APK.)

## Get the APK (automatic)
1. After you push, open the repo → **Actions** tab → **Build Android APK** (takes ~5-8 minutes).
2. Open the finished run → **Artifacts** → download **BananaBlaster-APK** (a zip containing `BananaBlaster.apk`).
3. Send the APK to your phone, tap it, and allow "Install unknown apps" when Android asks.

Want a permanent download link? Tag a release and the APK is attached to it automatically:
```bash
git tag v7.0
git push --tags
```
→ repo → **Releases**.

You can also run the build any time from Actions → Build Android APK → **Run workflow**.

## Play in the browser (optional)
Repo → **Settings → Pages → Source: GitHub Actions**. After the next push the game is live at `https://YOUR_NAME.github.io/banana-blaster/`.

## Build the APK on your own computer (optional)
Needs Node 20+, JDK 21 and Android Studio (SDK).
```bash
npm ci
npx cap add android
python3 tools/patch_android.py
npx cap sync android
cd android && ./gradlew assembleDebug
# APK: android/app/build/outputs/apk/debug/app-debug.apk
```

## Change things
- Game code: `www/index.html` (edit, commit, push → new APK is built automatically).
- App name / id: `capacitor.config.json` (`appName`, `appId`).
- Icon: replace the PNGs in `resources/android/mipmap-*/`.

## Google Play later
The workflow makes a **debug** APK (fine for sharing and testing). Play Store needs a signed release `.aab` with your own keystore - never commit the keystore to GitHub; store it as an Actions secret.
