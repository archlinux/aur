# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>

pkgname=phonebox-bin
pkgver=0.13.0
pkgrel=1
pkgdesc='Turn an old Android phone into a desk panel: PC stats, media and touch controls over USB or Wi-Fi (desktop agent)'
arch=('x86_64' 'aarch64')
url='https://github.com/ersinkoc/phonebox'
license=('MIT')
# strip corrupts the .NET single-file bundle
options=('!strip')
depends=('glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('playerctl: Now Playing widget and media controls'
            'libpulse: volume control (pactl)'
            'wireplumber: volume control (wpctl)'
            'android-tools: install the phone app and connect over USB (adb)'
            'xprintidle: idle detection')
source=('phonebox.png')
source_x86_64=("${pkgname}-${pkgver}.zip::https://github.com/ersinkoc/phonebox/releases/download/v${pkgver}/PhoneBoxAgent-${pkgver}-linux-x64.zip"
               "LICENSE::https://raw.githubusercontent.com/ersinkoc/phonebox/v${pkgver}/LICENSE")
source_aarch64=("${pkgname}-${pkgver}.zip::https://github.com/ersinkoc/phonebox/releases/download/v${pkgver}/PhoneBoxAgent-${pkgver}-linux-arm64.zip"
                "LICENSE::https://raw.githubusercontent.com/ersinkoc/phonebox/v${pkgver}/LICENSE")
sha256sums=('4048d51d6c94e80efbec083eb144f7e113428c6b1715c019f80abc7a47e1392f')
sha256sums_x86_64=('0b7dca3fd35c4f18558214ab2bea98f58c20326f2b8f1aeacb055b0bf38cad00'
                   'e3cfb97b744f8391177244cd991b126875adac85d13b76d526a5fd603fcb548b')
sha256sums_aarch64=('f264d8a8828c98dad8f388cef6189fc5feb782aabc404358a5f5cb855189f586'
                    'e3cfb97b744f8391177244cd991b126875adac85d13b76d526a5fd603fcb548b')

package() {
  cd "$srcdir"

  _dest="$pkgdir/usr/lib/phonebox"
  install -d "$_dest"
  install -m755 PhoneBoxAgent -t "$_dest"
  install -m644 config.default.json config.default.linux.json config.default.macos.json \
    templates.json widgets.json PhoneBoxAgent.staticwebassets.endpoints.json \
    THIRD-PARTY-NOTICES.txt -t "$_dest"

  # the agent resolves its config files relative to its own path, so expose a wrapper instead of a symlink
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/phonebox" <<'EOF'
#!/bin/sh
exec /usr/lib/phonebox/PhoneBoxAgent "$@"
EOF

  install -Dm644 phonebox.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/phonebox.png"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/phonebox.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=PhoneBox
Comment=Desk panel agent for an Android phone
Exec=phonebox
Icon=phonebox
Terminal=false
Categories=Network;Utility;
EOF

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

_post_msg() {
  cat <<EOF
==> How to open PhoneBox:
==>   1. Run "phonebox" (or launch "PhoneBox" from your application menu).
==>   2. Open http://127.0.0.1:8765 in your browser - panel editor and settings
==>      live there (running "phonebox" again also opens it).
==>   3. Connect your Android phone: over USB (android-tools, USB debugging on)
==>      or Wi-Fi pairing (Settings -> General -> Wi-Fi & Tailscale -> Pair).
==> Optional helpers: playerctl (media controls), xprintidle (idle detection).
EOF
}

post_install() {
  _post_msg
}

post_upgrade() {
  _post_msg
}
