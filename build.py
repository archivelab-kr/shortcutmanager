#!/usr/bin/env python3
"""Builds the ShortcutManager website: index.html (language redirect) and <lang>/index.html, privacy.html, support.html, switch-apps.html, command-tab.html.

All text lives in TEXT and GUIDES below (English and Korean). Run after changing it:  python3 build.py
The pages are plain static files for GitHub Pages (https://archivelab-kr.github.io/shortcutmanager/)."""
import html
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://archivelab-kr.github.io/shortcutmanager"
MAIL = "archivelabapps@gmail.com"
LANGS = {"en": "English", "ko": "한국어"}
UPDATED = {"en": "December 9, 2026", "ko": "2026년 12월 9일"}

TEXT = {
    "en": {
        "tagline": "Command twice. Then one key.",
        "description": "ShortcutManager is a pie menu for your Mac: press Command twice and one of Q W E R A S D F opens your app, folder or file. One hand, two beats.",
        "lead": "Just double-tap ⌘ and a menu opens right at your cursor. Press Q, W, E, R, A, S, D or F and the app opens the moment you press. Press again to go back.",
        "download": "Download on the Mac App Store", "requires": "macOS 14 or later · Apple silicon and Intel",
        "nav_support": "Support", "nav_privacy": "Privacy", "nav_guide": "Switching apps",
        "how": "How it works",
        "steps": [("Press Command twice", "Two quick taps of the left Command key open the pie where your pointer is. Holding the key, or using it in a shortcut like ⌘C, never opens it."),
                  ("Press the key on a slice", "Eight slices, eight keys under your left hand: Q W E R and A S D F. The app opens the moment you press. Press the same key again to go back to what you were doing."),
                  ("Press 2 for the back", "The pie has a back with eight more slices: 2 turns it over and 1 brings back the front. A scroll over the pie turns it too.")],
        "setup": "Set up in a minute",
        "setup_text": "The first time, the pie is filled with the apps you are using. In Settings you see the pie itself: click a slice and choose what goes there, and choose Back (2) above the pie to fill the back. Apps that are running are listed first, and a folder on a slice opens in Finder.",
        "shortcut": "Any app, a shortcut of its own",
        "shortcut_text": "Besides the pie, any app can have its own global shortcut. ShortcutManager tells you when it collides with a macOS shortcut or with another of your apps. Shortcuts from ShortcutManager 1.0 are carried over.",
        "price": "Free, and one purchase",
        "price_items": ["Free: three slices of the pie (Q, W, E) and one shortcut of your own.",
                        "One purchase, once, unlocks all sixteen slices, front and back, and as many shortcuts as you like.", "No subscription. No account."],
        "private": "Private by design",
        "private_text": "The app asks for no permission at all: no Accessibility, no Input Monitoring, no Screen Recording. What is on your pie stays on your Mac.",
        "private_link": "Read the privacy policy",
        "footer": "© 2026 ArchiveLab",
        "privacy_title": "Privacy policy", "updated": "Last updated",
        "privacy_lead": "ShortcutManager keeps your setup on your Mac. This page explains what the app stores, what it sends, and how to turn sending off.",
        "privacy": [
            ("What stays on your Mac", ["What is on your pie, your shortcuts and your settings are saved on your Mac only, inside the app's own folder.",
                                        "For a folder or file you put on the pie, the app keeps a bookmark macOS gives it so it can open that folder or file again. It does not read or copy other files.",
                                        "There is no account and no sync. Nothing of the above is sent to us or to anyone else."]),
            ("What is sent", ["To find and fix problems, the app sends anonymous crash reports and usage statistics through Google's Firebase (Crashlytics and Analytics).",
                              "This includes: crash details, which features are used (for example that the pie was opened or a slice was changed, and the number of the slice), whether the full version is unlocked and whether by purchase or with a redeemed code, the app version, the macOS version, the Mac model, the language and the country, and a random ID for this installation.",
                              "It never includes: the names of your apps, folders or files, your shortcuts, or anything you type.",
                              "The data is not linked to your identity, is not used to track you across apps or websites, and is not sold or used for advertising."]),
            ("Turning it off", ["Open Settings › General and switch off \"Send anonymous crash reports and usage statistics\". From then on the app sends nothing."]),
            ("Purchases", ["The purchase that unlocks all slices is handled by Apple. We do not receive your name, your Apple Account or your payment details; the app only learns whether the unlock is active and whether it was bought or redeemed with a code. That state is part of the usage statistics above, so it is not sent when they are switched off."]),
            ("Permissions", ["The app does not ask for Accessibility, Input Monitoring, Screen Recording or any other permission. It notices the Command key being tapped twice through the modifier-key state macOS reports; it cannot see what you type."]),
            ("Children", ["The app is not directed at children and collects no personal information from anyone."]),
            ("Changes and contact", ["If this policy changes, the new version is posted here with a new date.", f"Questions: {MAIL}"]),
        ],
        "support_title": "Support",
        "support_lead": f"Write to <a href=\"mailto:{MAIL}\">{MAIL}</a> and we'll help. Please include your macOS version and what you were doing when the problem happened.",
        "faq": [
            ("The pie does not open", "Tap the left Command key twice, quickly, without pressing anything else. Holding the key does not count. You can choose another key in Settings › Options. Check that ShortcutManager is running: its icon is in the menu bar."),
            ("How do I change what is on a slice?", "Open Settings from the menu bar icon, or click the center of the pie (comma works too while the pie is open). On the Pie tab, click a slice and choose an app, a folder or a file. \"Leave it empty\" clears it."),
            ("How do I use the back of the pie?", "With the pie open, press 2 for the back and 1 for the front, or scroll over the pie. The back starts empty: in Settings › Pie, choose Back (2) above the pie and click a slice. The back is part of the purchase."),
            ("A shortcut is not accepted", "A shortcut needs Command or Control; macOS does not give apps from the App Store shortcuts with only Option or Shift. If nothing happens when you press the keys, another app is already using that combination."),
            ("Some slices show a lock", "Three slices (Q, W, E) and one shortcut are free. Choose a locked slice, or Settings › General › \"Unlock everything…\", to buy the unlock once."),
            ("I bought the unlock on another Mac", "Open the unlock window and choose \"Restore Purchase\" while signed in to the same Apple Account."),
            ("It is not running after I restart my Mac", "Switch on Settings › General › \"Open at login\"."),
            ("A folder or file slice stopped working", "The folder or file was moved or renamed. Click its slice in Settings and choose it again."),
            ("How do I hide the menu bar icon, and get back to Settings?", "Switch off Settings › General › \"Show in the menu bar\". Open ShortcutManager again from Finder or Spotlight to show Settings."),
            ("How do I remove the app?", "Quit ShortcutManager from its menu bar icon and move it from Applications to the Trash."),
        ],
    },
    "ko": {
        "tagline": "⌘ 두 번, 그리고 키 하나",
        "description": "ShortcutManager는 Mac용 파이 메뉴 런처입니다. Command를 두 번 누르고 Q W E R A S D F 중 하나를 누르면 앱 · 폴더 · 파일이 열립니다. 한 손으로, 두 박자에.",
        "lead": "⌘만 두 번 누르면 마우스 끝에 바로 메뉴가 뜹니다. Q, W, E, R, A, S, D, F 중 하나를 누르자마자 바로 실행되고, 다시 누르면 보던 화면으로 돌아갑니다.",
        "download": "Mac App Store에서 받기", "requires": "macOS 14 이상 · Apple Silicon과 Intel",
        "nav_support": "지원", "nav_privacy": "개인정보", "nav_guide": "앱 전환 방법",
        "how": "쓰는 방법",
        "steps": [("Command를 두 번 누릅니다", "왼쪽 Command를 빠르게 두 번 누르면 커서 자리에 파이가 열립니다. 키를 길게 누르거나 ⌘C 같은 단축키로 쓸 때는 열리지 않습니다."),
                  ("칸에 적힌 키를 누릅니다", "여덟 칸에 왼손 자리의 키 여덟 개, Q W E R과 A S D F. 누르자마자 바로 실행되고, 같은 키를 다시 누르면 보던 화면으로 돌아갑니다."),
                  ("2를 누르면 뒷면이 나옵니다", "파이 뒷면에 여덟 칸이 더 있습니다. 2를 누르면 뒷면으로, 1을 누르면 앞면으로 돌아갑니다. 파이 위에서 스크롤해도 뒤집힙니다.")],
        "setup": "1분이면 끝나는 설정",
        "setup_text": "처음 실행하면 지금 쓰는 앱으로 파이가 채워져 있습니다. 설정에는 파이가 그대로 그려져 있어서, 칸을 누르고 넣을 것을 고르면 됩니다. 뒷면은 파이 위의 '뒷면 (2)'를 골라 채웁니다. 실행 중인 앱이 맨 위에 나오고, 폴더 칸을 고르면 Finder에서 그 폴더가 열립니다.",
        "shortcut": "원하는 앱에 원하는 단축키",
        "shortcut_text": "파이와 별개로, 어느 앱에든 전용 전역 단축키를 줄 수 있습니다. macOS 단축키나 다른 앱의 단축키와 겹치면 알려 줍니다. ShortcutManager 1.0의 단축키는 그대로 이어받습니다.",
        "price": "무료와 한 번의 결제",
        "price_items": ["무료: 파이 세 칸(Q, W, E)과 전용 단축키 하나.", "한 번 결제하면 앞뒤 열여섯 칸 전부와 전용 단축키를 원하는 만큼 쓸 수 있습니다.", "구독이 아닙니다. 계정도 없습니다."],
        "private": "개인정보를 지키는 설계",
        "private_text": "어떤 권한도 묻지 않습니다. 손쉬운 사용, 입력 모니터링, 화면 기록 권한이 필요 없습니다. 파이에 담은 것은 Mac에만 남습니다.",
        "private_link": "개인정보 처리방침 보기",
        "footer": "© 2026 ArchiveLab",
        "privacy_title": "개인정보 처리방침", "updated": "마지막 수정",
        "privacy_lead": "ShortcutManager는 설정을 Mac에만 보관합니다. 이 문서는 앱이 무엇을 저장하고, 무엇을 보내고, 보내기를 어떻게 끄는지 설명합니다.",
        "privacy": [
            ("Mac에만 남는 것", ["파이에 담은 것, 단축키, 설정은 Mac 안의 앱 전용 폴더에만 저장됩니다.",
                             "파이에 넣은 폴더나 파일은, 다시 열 수 있도록 macOS가 주는 북마크만 보관합니다. 다른 파일을 읽거나 복사하지 않습니다.",
                             "계정이 없고 동기화도 없습니다. 위 내용은 저희나 다른 누구에게도 보내지 않습니다."]),
            ("보내는 것", ["문제를 찾아 고치기 위해, 익명 충돌 보고와 사용 통계를 Google의 Firebase(Crashlytics, Analytics)로 보냅니다.",
                        "포함되는 것: 충돌 내용, 어떤 기능을 썼는지(예: 파이를 열었다, 칸을 바꿨다, 몇 번째 칸인지), 모든 칸이 열려 있는지와 그것이 구입인지 코드로 받은 것인지, 앱 버전, macOS 버전, Mac 모델, 언어와 국가, 이 설치를 구분하는 임의의 ID.",
                        "포함되지 않는 것: 앱 · 폴더 · 파일의 이름, 단축키, 입력한 내용.",
                        "이 데이터는 사용자의 신원과 연결되지 않으며, 다른 앱이나 웹사이트에 걸친 추적에 쓰이지 않고, 판매하거나 광고에 쓰지 않습니다."]),
            ("끄는 방법", ["설정 › 일반에서 '익명 충돌 보고와 사용 통계 보내기'를 끄면, 그때부터 아무것도 보내지 않습니다."]),
            ("구입", ["모든 칸을 여는 구입은 Apple이 처리합니다. 저희는 이름, Apple 계정, 결제 정보를 받지 않으며, 앱은 잠금 해제가 유효한지와 그것이 구입인지 코드로 받은 것인지만 압니다. 이 상태는 위의 사용 통계에 함께 보내므로, 사용 통계를 끄면 보내지 않습니다."]),
            ("권한", ["손쉬운 사용, 입력 모니터링, 화면 기록을 비롯한 어떤 권한도 요청하지 않습니다. Command를 두 번 누른 것은 macOS가 알려 주는 수식 키 상태로 알아채며, 입력하는 글자는 볼 수 없습니다."]),
            ("어린이", ["어린이를 대상으로 한 앱이 아니며, 누구에게서도 개인정보를 수집하지 않습니다."]),
            ("변경과 문의", ["이 방침이 바뀌면 새 날짜와 함께 이 페이지에 올립니다.", f"문의: {MAIL}"]),
        ],
        "support_title": "지원",
        "support_lead": f"<a href=\"mailto:{MAIL}\">{MAIL}</a>로 보내 주시면 도와 드리겠습니다. macOS 버전과, 문제가 생겼을 때 무엇을 하고 있었는지 함께 적어 주세요.",
        "faq": [
            ("파이가 열리지 않습니다", "왼쪽 Command를 다른 키 없이 빠르게 두 번 누릅니다. 길게 누르는 것은 해당하지 않습니다. 설정 › 옵션에서 다른 키로 바꿀 수 있습니다. ShortcutManager가 실행 중인지도 확인해 주세요(메뉴 막대에 아이콘이 있습니다)."),
            ("칸에 넣은 것을 바꾸려면?", "메뉴 막대 아이콘에서 설정을 열거나 파이 가운데를 클릭합니다(파이가 열린 채 쉼표를 눌러도 됩니다). 파이 탭에서 칸을 누르고 앱 · 폴더 · 파일을 고릅니다. '비워 두기'를 누르면 비웁니다."),
            ("파이 뒷면은 어떻게 쓰나요?", "파이가 열린 채 2를 누르면 뒷면, 1을 누르면 앞면이 나옵니다. 파이 위에서 스크롤해도 됩니다. 뒷면은 처음에 비어 있으므로, 설정 › 파이에서 파이 위의 '뒷면 (2)'를 고르고 칸을 눌러 채웁니다. 뒷면은 결제하면 쓸 수 있습니다."),
            ("단축키가 지정되지 않습니다", "단축키에는 Command나 Control이 들어가야 합니다. macOS는 App Store 앱에 Option이나 Shift만으로 된 단축키를 주지 않습니다. 키를 눌러도 반응이 없으면 다른 앱이 그 조합을 이미 쓰고 있는 것입니다."),
            ("자물쇠가 붙은 칸이 있습니다", "세 칸(Q, W, E)과 전용 단축키 하나가 무료입니다. 잠긴 칸을 고르거나 설정 › 일반 › '전부 잠금 해제…'에서 한 번 결제하면 모두 열립니다."),
            ("다른 Mac에서 이미 결제했습니다", "같은 Apple 계정으로 로그인한 상태에서 잠금 해제 창의 '구입 복원'을 누릅니다."),
            ("Mac을 재시동하면 실행되지 않습니다", "설정 › 일반 › '로그인할 때 실행'을 켭니다."),
            ("폴더나 파일 칸이 동작하지 않습니다", "그 폴더나 파일이 옮겨졌거나 이름이 바뀐 것입니다. 설정에서 그 칸을 눌러 다시 골라 주세요."),
            ("메뉴 막대 아이콘을 숨기려면? 숨긴 뒤 설정은 어떻게 여나요?", "설정 › 일반 › '메뉴 막대에 보이기'를 끕니다. Finder나 Spotlight에서 ShortcutManager를 다시 열면 설정이 나옵니다."),
            ("앱을 지우려면?", "메뉴 막대 아이콘에서 ShortcutManager를 종료한 뒤, 응용 프로그램 폴더에서 휴지통으로 옮깁니다."),
        ],
    },
}

# 안내 글(switch-apps.html). 본문은 직접 쓴 HTML이라 이스케이프하지 않음. 앱 링크의 ct는 App Store Connect 캠페인 이름
def store_link(ct):
    return f"https://apps.apple.com/app/apple-store/id1469338310?pt=120201957&ct={ct}&mt=12"


GUIDE = {
    "en": {
        "title": "How to switch apps on a Mac with one key: 7 ways compared",
        "description": "Command-Tab, Spotlight, the Shortcuts app, Raycast, rcmd, Thor and ShortcutManager: how each one jumps to an app from the keyboard, what it costs and which permissions it needs.",
        "lead": "Command-Tab works well with three apps open. With ten, you press Tab again and again and check the screen before you let go. "
                "Here are the ways to jump straight to the app you want, from what is built into macOS to small apps that do only this. "
                "I make ShortcutManager, the last one on the list, so I have also written where each of the others is the better choice.",
        "sections": [
            ("1. Command-Tab (built in)",
             "<p>Hold <kbd>⌘</kbd> and press <kbd>Tab</kbd> to move through your open apps, most recently used first. "
             "<kbd>⌘</kbd> <kbd>`</kbd> switches between the windows of the app in front. While the switcher is open, <kbd>H</kbd> hides the selected app and <kbd>Q</kbd> quits it. "
             "A minimized window does not come back by itself: hold <kbd>Option</kbd> before you let go of <kbd>⌘</kbd>. "
             '(<a href="https://support.apple.com/en-us/102650">Apple: Mac keyboard shortcuts</a>)</p>'
             "<p><b>Good for</b> going back and forth between two or three apps. <b>Less good</b> with many apps open, because the order changes every time you switch. <a href=\"command-tab.html\">Minimized windows and more Command-Tab keys</a></p>"),
            ("2. Spotlight (built in)",
             "<p>Press <kbd>⌘</kbd> <kbd>Space</kbd>, type the first letters of the app and press <kbd>Return</kbd>. It finds every app, including ones you rarely use, and needs no setup. "
             "Since macOS Tahoe, Spotlight also has an Apps view (<kbd>⌘</kbd> <kbd>1</kbd> while Spotlight is open), which replaces Launchpad.</p>"
             "<p><b>Good for</b> apps you open now and then. <b>Less good</b> for the apps you switch to all day: it takes three or four keys and a glance every time.</p>"),
            ("3. The Shortcuts app (built in)",
             "<p>System Settings cannot give an app its own keyboard shortcut, but the Shortcuts app can. Make a new shortcut with the <i>Open App</i> action and choose the app, "
             "then open the shortcut's details and choose <i>Add Keyboard Shortcut</i>. It then works in any app. "
             '(<a href="https://support.apple.com/guide/shortcuts-mac/apd163eb9f95/mac">Shortcuts User Guide for Mac</a>)</p>'
             "<p><b>Good for</b> a few apps when you don't want to install anything. <b>Less good</b> for many apps: you build a shortcut for each one, "
             "remember a key combination for each, and some combinations are already taken by the system.</p>"),
            ("4. Raycast hotkeys (free)",
             '<p><a href="https://www.raycast.com">Raycast</a> is a launcher that many people use instead of Spotlight. Select an app in Raycast, press <kbd>⌘</kbd> <kbd>K</kbd>, '
             "choose <i>Configure Command</i> and set a hotkey. The app then opens from anywhere while Raycast runs in the background. App hotkeys are part of the free version.</p>"
             "<p><b>Good for</b> people who already use Raycast. <b>Less good</b> if app switching is all you want: Raycast does much more, and some of its features ask for Accessibility permission.</p>"),
            ("5. rcmd",
             '<p><a href="https://lowtechguys.com/rcmd/">rcmd</a> uses the right <kbd>⌘</kbd> key. Hold it and press the first letter of an app, S for Safari or M for Mail, '
             "and you can change the letters. There is a free version and a one-time Pro license. It needs Accessibility permission. "
             "The older Mac App Store version is now called rcmd (classic) and is no longer developed.</p>"
             "<p><b>Good for</b> people who like the key to be the app's initial and don't mind granting Accessibility permission.</p>"),
            ("6. Thor and other shortcut apps",
             '<p><a href="https://github.com/gbammc/Thor">Thor</a> is free and open source: you give each app a global shortcut, and that is all it does. '
             '<a href="https://manico.im">Manico</a> opens apps with Option and a number (free, with a paid Pro upgrade). '
             '<a href="https://www.hammerspoon.org">Hammerspoon</a> lets you script it in Lua. '
             '<a href="https://alt-tab.app">AltTab</a> replaces Command-Tab with a window switcher that shows previews. '
             "Apptivate, which still appears in older lists, has not been updated since 2020 and is built for Intel Macs only, so I would not start with it today.</p>"),
            ("7. ShortcutManager",
             "<p>This is the one I make. Press the left <kbd>⌘</kbd> twice and a pie of eight apps opens under the pointer, with eight more on its back. "
             "Each slice shows its key, <kbd>Q</kbd> <kbd>W</kbd> <kbd>E</kbd> <kbd>R</kbd> and <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> <kbd>F</kbd>, all under your left hand. "
             "Press it and the app opens the moment you press; press it again to go back to what you were doing. Press <kbd>2</kbd> to turn the pie over and <kbd>1</kbd> to come back to the front. A folder on a slice opens in Finder.</p>"
             "{pie}"
             "<p>There is no chord to learn per app: the gesture is always the same, and the key is printed on the slice. Holding <kbd>⌘</kbd> or using it in a shortcut never opens the pie. "
             "Any app can also get its own global shortcut, and ShortcutManager tells you when one clashes with a macOS shortcut. "
             "It asks for no permission at all, not even Accessibility. Three slices and one shortcut are free; one purchase unlocks all sixteen slices and as many shortcuts as you like. No subscription.</p>"
             "<p><b>Good for</b> the apps you switch between all day, up to sixteen. <b>Less good</b> if you need more than sixteen apps on the pie, "
             "or want each key to match the app's name: the keys are always Q W E R A S D F. "
             f'<a href="{store_link("guide-en")}">ShortcutManager on the Mac App Store</a></p>'),
            ("At a glance",
             "<table><thead><tr><th>Way</th><th>How you open an app</th><th>Price</th><th>Permission</th></tr></thead><tbody>"
             "<tr><td>Command-Tab</td><td>⌘ Tab, then Tab until it's selected</td><td>Built in</td><td>None</td></tr>"
             "<tr><td>Spotlight</td><td>⌘ Space, type, Return</td><td>Built in</td><td>None</td></tr>"
             "<tr><td>Shortcuts app</td><td>A shortcut you make for each app</td><td>Built in</td><td>None</td></tr>"
             "<tr><td>Raycast</td><td>A hotkey you set for each app</td><td>Free</td><td>Accessibility for some features</td></tr>"
             "<tr><td>rcmd</td><td>Right ⌘ + the app's letter</td><td>Free, Pro one-time</td><td>Accessibility</td></tr>"
             "<tr><td>Thor</td><td>A shortcut you set for each app</td><td>Free</td><td>—</td></tr>"
             "<tr><td>ShortcutManager</td><td>⌘ twice, then Q W E R A S D F</td><td>Free for 3, one-time purchase</td><td>None</td></tr>"
             "</tbody></table>"),
            ("Which one to pick",
             "<ul><li>Two or three apps: Command-Tab is enough.</li>"
             "<li>Apps you open once in a while: Spotlight.</li>"
             "<li>A few fixed apps without installing anything: the Shortcuts app.</li>"
             "<li>You already live in Raycast: its app hotkeys.</li>"
             "<li>You want the app's initial as the key and are fine with Accessibility permission: rcmd.</li>"
             "<li>One gesture for up to sixteen apps, with no permission to grant: ShortcutManager.</li></ul>"),
        ],
        "updated": "December 9, 2026",
    },
    "ko": {
        "title": "Mac에서 키 하나로 앱 바꾸는 방법 7가지 비교",
        "description": "Command-Tab, Spotlight, 단축어 앱, Raycast, rcmd, Thor, ShortcutManager로 키보드에서 바로 앱을 여는 방법과 가격, 필요한 권한을 비교합니다.",
        "lead": "앱을 서너 개만 띄워 두면 Command-Tab으로 충분합니다. 하지만 열 개쯤 되면 Tab을 여러 번 누르고, 손을 떼기 전에 화면을 확인해야 합니다. "
                "이 글에서는 원하는 앱으로 바로 가는 방법을 macOS에 들어 있는 기능부터 이 일만 하는 작은 앱까지 정리했습니다. "
                "저는 목록 마지막에 있는 ShortcutManager를 만들고 있어서, 다른 방법이 더 나은 경우도 함께 적었습니다.",
        "sections": [
            ("1. Command-Tab (기본 기능)",
             "<p><kbd>⌘</kbd>를 누른 채 <kbd>Tab</kbd>을 누르면 열린 앱을 최근에 쓴 순서대로 넘겨 볼 수 있습니다. "
             "<kbd>⌘</kbd> <kbd>`</kbd>는 앞에 있는 앱의 창끼리 바꿉니다. 앱 전환기가 떠 있을 때 <kbd>H</kbd>를 누르면 고른 앱을 가리고, <kbd>Q</kbd>를 누르면 종료합니다. "
             "최소화한 창은 저절로 돌아오지 않으므로, <kbd>⌘</kbd>에서 손을 떼기 전에 <kbd>Option</kbd>을 누르고 있어야 합니다. "
             '(<a href="https://support.apple.com/ko-kr/102650">Apple: Mac 키보드 단축키</a>)</p>'
             "<p><b>잘 맞는 경우</b>: 앱 두세 개를 오갈 때. <b>아쉬운 점</b>: 앱을 많이 띄워 두면 전환할 때마다 순서가 바뀝니다. <a href=\"command-tab.html\">최소화한 창 열기와 다른 키 보기</a></p>"),
            ("2. Spotlight (기본 기능)",
             "<p><kbd>⌘</kbd> <kbd>스페이스 바</kbd>를 누르고 앱 이름의 앞 글자 몇 개를 친 다음 <kbd>Return</kbd>을 누릅니다. 가끔 쓰는 앱까지 모두 찾아 주고, 따로 설정할 것도 없습니다. "
             "macOS Tahoe부터는 Spotlight에 앱 보기(Spotlight를 연 채 <kbd>⌘</kbd> <kbd>1</kbd>)가 생겨 Launchpad를 대신합니다.</p>"
             "<p><b>잘 맞는 경우</b>: 가끔 여는 앱. <b>아쉬운 점</b>: 하루 종일 오가는 앱에 쓰기에는 매번 키를 서너 번 누르고 화면을 봐야 합니다.</p>"),
            ("3. 단축어 앱 (기본 기능)",
             "<p>시스템 설정에서는 앱마다 키보드 단축키를 줄 수 없지만, 단축어 앱으로는 할 수 있습니다. 새 단축어에 <i>앱 열기</i> 동작을 넣고 앱을 고른 다음, "
             "단축어 세부사항에서 <i>키보드 단축키 추가</i>를 고릅니다. 그러면 어느 앱에서든 그 단축키가 동작합니다. "
             '(<a href="https://support.apple.com/ko-kr/guide/shortcuts-mac/apd163eb9f95/mac">Mac용 단축어 사용 설명서</a>)</p>'
             "<p><b>잘 맞는 경우</b>: 아무것도 설치하지 않고 앱 몇 개만 지정할 때. <b>아쉬운 점</b>: 앱이 많으면 앱마다 단축어를 만들고 키 조합을 따로 외워야 하며, "
             "시스템이 이미 쓰고 있는 조합은 지정할 수 없습니다.</p>"),
            ("4. Raycast 단축키 (무료)",
             '<p><a href="https://www.raycast.com">Raycast</a>는 Spotlight 대신 많이 쓰는 런처입니다. Raycast에서 앱을 고르고 <kbd>⌘</kbd> <kbd>K</kbd>를 누른 뒤 '
             "<i>Configure Command</i>에서 단축키를 정하면, Raycast가 뒤에서 실행되는 동안 어디서든 그 앱이 열립니다. 앱 단축키는 무료 버전으로 쓸 수 있습니다.</p>"
             "<p><b>잘 맞는 경우</b>: 이미 Raycast를 쓰고 있을 때. <b>아쉬운 점</b>: 앱 전환만 필요하다면 기능이 너무 많고, 일부 기능은 손쉬운 사용 권한을 요청합니다.</p>"),
            ("5. rcmd",
             '<p><a href="https://lowtechguys.com/rcmd/">rcmd</a>는 오른쪽 <kbd>⌘</kbd>를 씁니다. 오른쪽 <kbd>⌘</kbd>를 누른 채 앱 이름의 첫 글자(Safari는 S, Mail은 M)를 누르면 그 앱이 열리고, '
             "글자는 바꿀 수 있습니다. 무료 버전과 한 번 결제하는 Pro가 있고, 손쉬운 사용 권한이 필요합니다. "
             "예전 Mac App Store 버전은 이제 rcmd (classic)이라는 이름으로 남아 있고 더 개발되지 않습니다.</p>"
             "<p><b>잘 맞는 경우</b>: 앱 이름 첫 글자를 키로 쓰는 방식이 좋고, 손쉬운 사용 권한을 줘도 괜찮을 때.</p>"),
            ("6. Thor와 그 밖의 단축키 앱",
             '<p><a href="https://github.com/gbammc/Thor">Thor</a>는 무료 오픈 소스 앱으로, 앱마다 전역 단축키를 주는 일만 합니다. '
             '<a href="https://manico.im">Manico</a>는 Option과 숫자로 앱을 엽니다(무료, Pro는 유료). '
             '<a href="https://www.hammerspoon.org">Hammerspoon</a>으로는 Lua 스크립트로 직접 만들 수 있고, '
             '<a href="https://alt-tab.app">AltTab</a>은 Command-Tab을 창 미리보기가 나오는 전환기로 바꿔 줍니다. '
             "예전 추천 목록에 자주 나오는 Apptivate는 2020년 이후 업데이트가 없고 Intel Mac용으로만 만들어져 있어서, 지금 새로 쓰기에는 권하지 않습니다.</p>"),
            ("7. ShortcutManager",
             "<p>제가 만드는 앱입니다. 왼쪽 <kbd>⌘</kbd>를 두 번 누르면 앱 여덟 개가 담긴 파이가 커서 자리에 열리고, 뒷면에 여덟 개가 더 있습니다. "
             "칸마다 키가 적혀 있는데, 왼손 자리의 <kbd>Q</kbd> <kbd>W</kbd> <kbd>E</kbd> <kbd>R</kbd>과 <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> <kbd>F</kbd>입니다. "
             "키를 누르자마자 그 앱이 바로 실행되고, 한 번 더 누르면 보던 화면으로 돌아갑니다. <kbd>2</kbd>를 누르면 파이가 뒷면으로, <kbd>1</kbd>을 누르면 앞면으로 돌아갑니다. 칸에 폴더를 넣으면 Finder에서 그 폴더가 열립니다.</p>"
             "{pie}"
             "<p>앱마다 키 조합을 외울 필요가 없습니다. 동작은 늘 같고, 누를 키는 칸에 적혀 있습니다. <kbd>⌘</kbd>를 길게 누르거나 단축키로 쓸 때는 파이가 열리지 않습니다. "
             "파이와 따로 앱마다 전역 단축키를 줄 수도 있고, macOS 단축키와 겹치면 알려 줍니다. "
             "손쉬운 사용을 비롯해 어떤 권한도 요청하지 않습니다. 세 칸과 단축키 하나는 무료이고, 한 번 결제하면 앞뒤 열여섯 칸 전부와 단축키를 원하는 만큼 쓸 수 있습니다. 구독이 아닙니다.</p>"
             "<p><b>잘 맞는 경우</b>: 하루 종일 오가는 앱 열여섯 개까지. <b>아쉬운 점</b>: 파이에 열여섯 개보다 많이 넣을 수 없고, "
             "키가 늘 Q W E R A S D F라서 앱 이름과 키를 맞출 수는 없습니다. "
             f'<a href="{store_link("guide-ko")}">Mac App Store에서 ShortcutManager 보기</a></p>'),
            ("한눈에 비교",
             "<table><thead><tr><th>방법</th><th>앱을 여는 방법</th><th>가격</th><th>권한</th></tr></thead><tbody>"
             "<tr><td>Command-Tab</td><td>⌘ Tab, 원하는 앱이 나올 때까지 Tab</td><td>기본 기능</td><td>없음</td></tr>"
             "<tr><td>Spotlight</td><td>⌘ 스페이스 바, 이름 입력, Return</td><td>기본 기능</td><td>없음</td></tr>"
             "<tr><td>단축어 앱</td><td>앱마다 직접 만든 단축키</td><td>기본 기능</td><td>없음</td></tr>"
             "<tr><td>Raycast</td><td>앱마다 정한 단축키</td><td>무료</td><td>일부 기능에 손쉬운 사용</td></tr>"
             "<tr><td>rcmd</td><td>오른쪽 ⌘ + 앱 첫 글자</td><td>무료, Pro는 한 번 결제</td><td>손쉬운 사용</td></tr>"
             "<tr><td>Thor</td><td>앱마다 정한 단축키</td><td>무료</td><td>—</td></tr>"
             "<tr><td>ShortcutManager</td><td>⌘ 두 번, 그리고 Q W E R A S D F</td><td>세 칸 무료, 한 번 결제</td><td>없음</td></tr>"
             "</tbody></table>"),
            ("무엇을 고를까",
             "<ul><li>앱 두세 개를 오간다면 Command-Tab으로 충분합니다.</li>"
             "<li>가끔 여는 앱은 Spotlight가 편합니다.</li>"
             "<li>아무것도 설치하지 않고 앱 몇 개만 지정하려면 단축어 앱을 씁니다.</li>"
             "<li>이미 Raycast를 쓰고 있다면 Raycast의 앱 단축키가 좋습니다.</li>"
             "<li>앱 이름 첫 글자를 키로 쓰고 싶고 손쉬운 사용 권한을 줘도 괜찮다면 rcmd가 맞습니다.</li>"
             "<li>권한 없이, 하나의 동작으로 앱 열여섯 개까지 오가고 싶다면 ShortcutManager를 써 보세요.</li></ul>"),
        ],
        "updated": "2026년 12월 9일",
    },
}

# 두 번째 안내 글(command-tab.html): Command-Tab이 생각대로 안 될 때
COMMAND_TAB = {
    "en": {
        "title": "Command-Tab on Mac: open minimized windows and switch between windows of one app",
        "description": "Why Command-Tab switches to an app but shows no window, how to bring back a minimized window with Option, and how to move between windows of the same app on a Mac.",
        "lead": "Command-Tab switches between whole apps. If every window of an app is minimized or closed, it can take you there and show nothing. "
                "To bring back a minimized window, hold <kbd>Option</kbd> before you let go of <kbd>⌘</kbd>.",
        "sections": [
            ("Bring back a minimized window",
             "<ol><li>Hold <kbd>⌘</kbd> and press <kbd>Tab</kbd> until the app is selected.</li>"
             "<li>Keep <kbd>⌘</kbd> down and press and hold <kbd>Option</kbd>.</li>"
             "<li>Let go of <kbd>⌘</kbd> first, then <kbd>Option</kbd>.</li></ol>"
             "<p>If several windows are minimized, only one comes back, and it may not work in every app. If the window was closed, switch to the app and press <kbd>⌘</kbd> <kbd>N</kbd> to open a new one. Some apps use a different shortcut for that.</p>"
             "<p>If you minimize windows often, hiding the app with <kbd>⌘</kbd> <kbd>H</kbd> is easier to undo: Command-Tab shows a hidden app again without the extra key.</p>"),
            ("Switch between windows of the same app",
             "<p>Press <kbd>⌘</kbd> <kbd>`</kbd> (the key above Tab). Add <kbd>Shift</kbd> to go the other way. "
             "If your keyboard layout has another character there, look up <i>Move focus to next window</i> in System Settings › Keyboard › Keyboard Shortcuts › Keyboard and set the keys you like.</p>"
             "<p>To see all of the front app's windows at once, press <kbd>Control</kbd> <kbd>↓</kbd>. "
             '(<a href="https://support.apple.com/102650">Apple: Mac keyboard shortcuts</a>)</p>'),
            ("More keys while the switcher is open",
             "<p>Keep <kbd>⌘</kbd> down and use these on the selected app.</p>"
             "<table><thead><tr><th>Key</th><th>What it does</th></tr></thead><tbody>"
             "<tr><td>← →</td><td>Move the selection</td></tr>"
             "<tr><td>H</td><td>Hide the app, or show it again</td></tr>"
             "<tr><td>Q</td><td>Quit the app</td></tr>"
             "<tr><td>Esc</td><td>Close the switcher and stay where you are</td></tr>"
             "</tbody></table>"),
            ("The switcher appears on the wrong display",
             "<p>With two displays, the switcher opens on the display that shows the Dock. Move the pointer to the bottom edge of the other display and hold it there for a moment; the Dock moves over, and so does the switcher. If your Dock is on the side of the screen, use that edge instead.</p>"
             "<p>If the Dock doesn't move, check that <i>Displays have separate Spaces</i> is on in System Settings › Desktop &amp; Dock.</p>"),
            ("When another tool fits better",
             "<p>If you'd rather pick from window previews, like Alt+Tab on Windows, <a href=\"https://alt-tab.app\">AltTab</a> does that. The core features are free.</p>"
             "<p>Command-Tab reorders your apps every time you switch, so if you move between the same eight or so, you have to look before you let go. I make ShortcutManager, an app for this. "
             "Just double-tap <kbd>⌘</kbd> and a round menu opens right at your cursor, with a key on every slice. The app opens the moment you press its key. Press again to go back. An app with only minimized windows comes back with a window.</p>"
             "<p>"
             "Three slices are free, and one purchase unlocks all sixteen. It opens apps, folders and files, so it can't pick one window out of several. "
             f'<a href="{store_link("cmdtab-en")}">ShortcutManager on the Mac App Store</a></p>'
             '<p>Prices and permissions of the other options are in <a href="switch-apps.html">7 ways to switch apps compared</a>.</p>'),
        ],
        "updated": "December 24, 2026",
    },
    "ko": {
        "title": "맥 Command-Tab으로 최소화한 창 열기, 같은 앱의 창 전환하기",
        "description": "맥에서 Command-Tab을 눌러도 창이 안 보이는 이유와 Option으로 최소화한 창을 여는 방법, 같은 앱의 창을 바꾸는 단축키를 정리했습니다.",
        "lead": "Command-Tab은 앱 단위로 바꾸는 단축키입니다. 그래서 창을 모두 최소화했거나 닫은 앱으로 가면 화면에 아무것도 나타나지 않을 수 있습니다. "
                "최소화한 창을 열려면 <kbd>⌘</kbd>에서 손을 떼기 전에 <kbd>Option</kbd>을 누르세요.",
        "sections": [
            ("최소화한 창 다시 열기",
             "<ol><li><kbd>⌘</kbd>를 누른 채 <kbd>Tab</kbd>을 눌러 앱을 고릅니다.</li>"
             "<li><kbd>⌘</kbd>를 계속 누르면서 <kbd>Option</kbd>도 누릅니다.</li>"
             "<li><kbd>⌘</kbd>에서 먼저 손을 떼고, 그다음 <kbd>Option</kbd>에서도 손을 뗍니다.</li></ol>"
             "<p>창을 여러 개 최소화했다면 하나만 돌아오고, 앱에 따라 동작하지 않을 수도 있습니다. 창을 닫은 경우에는 앱으로 간 다음 <kbd>⌘</kbd> <kbd>N</kbd>으로 새 창을 여세요. 새 창 단축키가 다른 앱도 있습니다.</p>"
             "<p>창을 자주 최소화한다면 <kbd>⌘</kbd> <kbd>H</kbd>로 앱을 가리는 편이 편합니다. 가린 앱은 Command-Tab만으로 다시 나타납니다.</p>"),
            ("같은 앱의 창끼리 바꾸기",
             "<p><kbd>⌘</kbd> <kbd>`</kbd>를 누릅니다. Tab 바로 위에 있는 키이고, <kbd>Shift</kbd>를 더하면 반대 순서로 바뀝니다. "
             "키보드 배열이 달라 그 자리에 다른 글자가 있거나 키가 불편하면 시스템 설정 › 키보드 › 키보드 단축키 › 키보드에서 <i>다음 윈도우로 초점 이동</i>을 찾아 다른 조합으로 바꿀 수 있습니다.</p>"
             "<p>지금 쓰는 앱의 창을 한꺼번에 보려면 <kbd>Control</kbd> <kbd>↓</kbd>를 누릅니다. "
             '(<a href="https://support.apple.com/ko-kr/102650">Apple: Mac 키보드 단축키</a>)</p>'),
            ("앱 전환기가 떠 있을 때 쓰는 키",
             "<p><kbd>⌘</kbd>를 누르고 있는 동안, 고른 앱에 아래 키를 쓸 수 있습니다.</p>"
             "<table><thead><tr><th>키</th><th>동작</th></tr></thead><tbody>"
             "<tr><td>← →</td><td>다른 앱 고르기</td></tr>"
             "<tr><td>H</td><td>앱 가리기, 다시 누르면 보이기</td></tr>"
             "<tr><td>Q</td><td>앱 종료</td></tr>"
             "<tr><td>Esc</td><td>바꾸지 않고 전환기 닫기</td></tr>"
             "</tbody></table>"),
            ("전환기가 다른 모니터에 나타날 때",
             "<p>모니터가 두 대면 앱 전환기는 Dock이 있는 쪽에 뜹니다. 원하는 모니터의 맨 아래로 포인터를 옮기고 잠시 기다리면 Dock이 그쪽으로 옮겨 오고, 전환기도 거기에 나타납니다. Dock을 화면 옆에 두었다면 그쪽 가장자리로 옮기세요.</p>"
             "<p>Dock이 옮겨 오지 않으면 시스템 설정 › 데스크탑 및 Dock에서 <i>각각의 Spaces가 있는 디스플레이</i>가 켜져 있는지 확인하세요.</p>"),
            ("다른 앱이 더 맞는 경우",
             "<p>윈도우의 Alt + Tab처럼 창 미리보기를 보고 고르고 싶다면 <a href=\"https://alt-tab.app\">AltTab</a>이 맞습니다. 기본 기능은 무료입니다.</p>"
             "<p>Command-Tab은 앱 순서가 매번 바뀝니다. 앱 여덟 개쯤을 계속 오가면 손을 떼기 전에 매번 화면을 봐야 합니다. 제가 만드는 ShortcutManager는 이럴 때 쓰는 앱입니다. "
             "<kbd>⌘</kbd>만 두 번 누르면 마우스 끝에 바로 메뉴가 뜨고, 칸에 적힌 키를 누르자마자 앱이 바로 실행됩니다. 다시 누르면 보던 화면으로 돌아갑니다. 창을 모두 최소화한 앱도 창과 함께 돌아옵니다.</p>"
             "<p>"
             "세 칸은 무료이고, 한 번 결제하면 열여섯 칸을 모두 씁니다. 앱과 폴더, 파일을 여는 앱이라서 여러 창 가운데 하나를 고를 수는 없습니다. "
             f'<a href="{store_link("cmdtab-ko")}">Mac App Store에서 ShortcutManager 보기</a></p>'
             '<p>다른 방법들의 가격과 권한은 <a href="switch-apps.html">앱 바꾸는 방법 7가지 비교</a>에 있습니다.</p>'),
        ],
        "updated": "2026년 12월 24일",
    },
}

GUIDES = {"switch-apps": GUIDE, "command-tab": COMMAND_TAB}

e = html.escape


def page(lang, name, title, description, body):
    t = TEXT[lang]
    path = "" if name == "index" else f"{name}.html"
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/{path}">\n' for l in LANGS)
    options = "".join(f'<option value="../{l}/{path or "./"}"{" selected" if l == lang else ""}>{n}</option>' for l, n in LANGS.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{BASE}/{lang}/{path}">
{alternates}<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ShortcutManager">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{BASE}/{lang}/{path}">
<meta property="og:image" content="{BASE}/assets/pie-{lang}.jpg">
<link rel="icon" type="image/png" href="../assets/favicon.png">
<link rel="apple-touch-icon" href="../assets/icon-256.png">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="./"><img src="../assets/icon-256.png" alt="" width="34" height="34">ShortcutManager</a>
  <nav>
    <a href="switch-apps.html">{e(t["nav_guide"])}</a>
    <a href="support.html">{e(t["nav_support"])}</a>
    <a href="privacy.html">{e(t["nav_privacy"])}</a>
    <select aria-label="Language" onchange="location.href=this.value">{options}</select>
  </nav>
</header>
<main>
{body}
</main>
<footer><span>{e(t["footer"])}</span> · <a href="./">ShortcutManager</a> · <a href="switch-apps.html">{e(t["nav_guide"])}</a> · <a href="support.html">{e(t["nav_support"])}</a> · <a href="privacy.html">{e(t["nav_privacy"])}</a></footer>
</body>
</html>
"""


def video(lang, name, label):
    return (f'<video class="demo" autoplay muted loop playsinline preload="metadata" poster="../assets/{name}-{lang}.jpg" aria-label="{e(label)}">'
            f'<source src="../assets/{name}-{lang}.mp4" type="video/mp4"></video>')


def home(lang):
    t = TEXT[lang]
    steps = "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t["steps"])
    prices = "".join(f"<li>{e(p)}</li>" for p in t["price_items"])
    body = f"""<section class="hero">
  <h1>{e(t["tagline"])}</h1>
  <p class="lead">{e(t["lead"])}</p>
  <p><a class="button" href="{e(store_link("web-" + lang))}">{e(t["download"])}</a></p>
  <p class="small">{e(t["requires"])}</p>
  {video(lang, "preview", t["tagline"])}
</section>
<section><h2>{e(t["how"])}</h2><ol class="steps">{steps}</ol></section>
<section class="split"><div><h2>{e(t["setup"])}</h2><p>{e(t["setup_text"])}</p></div>
  <img src="../assets/settings-{lang}.jpg" alt="{e(t["setup"])}" loading="lazy" width="1440" height="900"></section>
<section><h2>{e(t["shortcut"])}</h2><p>{e(t["shortcut_text"])}</p>{video(lang, "shortcut", t["shortcut"])}</section>
<section class="cards"><div><h2>{e(t["price"])}</h2><ul>{prices}</ul></div>
  <div><h2>{e(t["private"])}</h2><p>{e(t["private_text"])}</p><p><a href="privacy.html">{e(t["private_link"])}</a></p></div></section>
<section class="hero"><p><a class="button" href="{e(store_link("web-" + lang))}">{e(t["download"])}</a></p>
  <p><a href="https://macpip.com/apps/shortcutmanager?ref=badge"><img src="https://macpip.com/badge/shortcutmanager.svg" height="58" alt="Listed on MacPip"></a></p></section>"""
    return page(lang, "index", f'ShortcutManager: {t["tagline"]}', t["description"], body)


def privacy(lang):
    t = TEXT[lang]
    sections = "".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in ps) for h, ps in t["privacy"])
    body = f'<article><h1>{e(t["privacy_title"])}</h1><p class="lead">{e(t["privacy_lead"])}</p>{sections}<p class="small">{e(t["updated"])}: {UPDATED[lang]}</p></article>'
    return page(lang, "privacy", f'{t["privacy_title"]} | ShortcutManager', t["privacy_lead"], body)


def support(lang):
    t = TEXT[lang]
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    body = f'<article><h1>{e(t["support_title"])}</h1><p class="lead">{t["support_lead"]}</p>{faq}</article>'
    return page(lang, "support", f'{t["support_title"]} | ShortcutManager', html.unescape(t["support_lead"]).split("<")[0] + MAIL, body)


def guide(lang, name):
    g = GUIDES[name][lang]
    pie = video(lang, "preview", TEXT[lang]["tagline"])
    sections = "".join(f"<h2>{e(h)}</h2>{body.replace('{pie}', pie)}" for h, body in g["sections"])
    body = (f'<article class="guide"><h1>{e(g["title"])}</h1><p class="lead">{g["lead"]}</p>{sections}'
            f'<p class="small">{e(TEXT[lang]["updated"])}: {g["updated"]}</p></article>')
    return page(lang, name, g["title"], g["description"], body)


INDEX = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ShortcutManager</title>
<meta name="description" content="{e(TEXT["en"]["description"])}">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="alternate" hreflang="ko" href="{BASE}/ko/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<link rel="icon" type="image/png" href="assets/favicon.png">
<script>
(function () {{
  var prefs = navigator.languages || [navigator.language || "en"], pick = "en";
  for (var i = 0; i < prefs.length; i++) {{ if (prefs[i].toLowerCase().indexOf("ko") === 0) {{ pick = "ko"; break; }} if (prefs[i].toLowerCase().indexOf("en") === 0) break; }}
  location.replace(pick + "/");
}})();
</script>
</head>
<body><p><a href="en/">English</a> · <a href="ko/">한국어</a></p></body>
</html>
"""

STYLE = """:root { --bg: #fffaf5; --text: #23181c; --muted: #6d5c62; --card: #ffffff; --line: #f0dfd8; --accent: #f0527c; --accent2: #ffa63d; }
@media (prefers-color-scheme: dark) { :root { --bg: #1b1517; --text: #f6ecee; --muted: #b9a7ad; --card: #261d20; --line: #3a2c30; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text); font: 17px/1.65 -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Segoe UI", sans-serif; word-break: keep-all; }
a { color: var(--accent); }
.top, main, footer { max-width: 980px; margin: 0 auto; padding: 0 20px; }
.top { display: flex; align-items: center; justify-content: space-between; padding-top: 18px; padding-bottom: 18px; gap: 12px; flex-wrap: wrap; }
.brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 19px; color: var(--text); text-decoration: none; }
.brand img { border-radius: 8px; }
nav { display: flex; align-items: center; gap: 16px; }
nav a { color: var(--muted); text-decoration: none; }
nav select { font: inherit; font-size: 15px; padding: 4px 8px; border-radius: 8px; border: 1px solid var(--line); background: var(--card); color: var(--text); }
section, article { padding: 34px 0; }
.hero { text-align: center; }
h1 { font-size: clamp(34px, 6vw, 58px); line-height: 1.12; margin: 18px 0 14px; letter-spacing: -0.02em;
     background: linear-gradient(100deg, var(--accent2), var(--accent)); -webkit-background-clip: text; background-clip: text; color: transparent; }
article h1 { font-size: clamp(30px, 5vw, 44px); }
h2 { font-size: 26px; margin: 0 0 10px; letter-spacing: -0.01em; }
article h2 { font-size: 21px; margin-top: 30px; }
h3 { font-size: 19px; margin: 0 0 4px; }
.lead { font-size: 20px; color: var(--muted); max-width: 720px; margin: 0 auto 22px; }
article .lead { margin-left: 0; }
.small { font-size: 14px; color: var(--muted); }
.button { display: inline-block; padding: 14px 28px; border-radius: 999px; color: #fff; font-weight: 700; text-decoration: none;
          background: linear-gradient(100deg, var(--accent2), var(--accent)); box-shadow: 0 8px 24px rgba(240, 82, 124, .28); }
.demo, .split img { width: 100%; height: auto; border-radius: 18px; margin-top: 26px; box-shadow: 0 18px 50px rgba(120, 40, 60, .22); display: block; }
.steps { list-style: none; padding: 0; margin: 18px 0 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; counter-reset: step; }
.steps li { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 20px; counter-increment: step; }
.steps li::before { content: counter(step); display: inline-grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; color: #fff; font-weight: 700; margin-bottom: 10px;
                    background: linear-gradient(100deg, var(--accent2), var(--accent)); }
.steps p, .cards p, .cards li { color: var(--muted); margin: 0; }
.split { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 28px; align-items: center; }
.split img { margin-top: 0; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; }
.cards > div { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 24px; }
.cards ul { margin: 0; padding-left: 20px; }
.cards p + p { margin-top: 10px; }
article { max-width: 720px; }
.guide table { border-collapse: collapse; width: 100%; font-size: 15px; margin: 14px 0; }
.guide th, .guide td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); }
.guide kbd { font: inherit; font-size: .9em; padding: 1px 6px; border: 1px solid var(--line); border-radius: 6px; background: var(--card); }
.guide .demo { margin: 14px 0 22px; }
details { border-bottom: 1px solid var(--line); padding: 14px 0; }
summary { cursor: pointer; font-weight: 600; }
details p { color: var(--muted); margin: 8px 0 0; }
footer { padding-top: 26px; padding-bottom: 40px; color: var(--muted); font-size: 14px; border-top: 1px solid var(--line); margin-top: 30px; }
footer a { color: var(--muted); }
@media (prefers-reduced-motion: reduce) { video { display: none; } }
"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(text)


write("index.html", INDEX)
write("assets/style.css", STYLE)
for lang in LANGS:
    write(f"{lang}/index.html", home(lang))
    write(f"{lang}/privacy.html", privacy(lang))
    write(f"{lang}/support.html", support(lang))
    for name in GUIDES:
        write(f"{lang}/{name}.html", guide(lang, name))
urls = [f"{BASE}/{lang}/{p}" for lang in LANGS for p in ("", *(f"{g}.html" for g in GUIDES), "privacy.html", "support.html")]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("built", 1 + (3 + len(GUIDES)) * len(LANGS), "pages")
