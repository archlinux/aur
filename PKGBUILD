# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=fireblood-bin
pkgver=0.1.12
_gecko_ver=0.1.12
pkgrel=1
pkgdesc="Low-RAM Gecko/Fission browser runtime, drop-in allocator, smart cache, and Code-Mode MCP in Pure Blood"
arch=('x86_64')
url="https://github.com/cinderflaer/fireblood"
license=('MIT' 'MPL-2.0')
depends=(
  'alsa-lib'
  'dbus-glib'
  'glibc'
  'gtk3'
  'libxt'
  'mime-types'
  'nss'
)
optdepends=(
  'ffmpeg: H.264/AAC/MP3 media playback'
  'libva: hardware VA-API video decoding'
  'pipewire: PipeWire audio and Wayland screen sharing'
  'sqlite: WAL checkpointing for live cookie snapshots in fireblood-mcp'
)
provides=('fireblood' 'fireblood-mcp')
conflicts=('fireblood' 'fireblood-mcp')
options=('!strip' '!debug')
source=(
  "fireblood-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/fireblood-${pkgver}-linux-x86_64.tar.gz"
  "gargoyle-${_gecko_ver}-linux-x86_64.tar.xz::${url}/releases/download/v${pkgver}/gargoyle-${_gecko_ver}-linux-x86_64.tar.xz"
  "fireblood.desktop"
  "LICENSE"
)
sha256sums=(
  '154f590c2bbd4cfc77804e580989095f3cfdde91093fe70285afed21f029321a'
  '601d2349826ab90e3867e1e4854494a7542229fa14070f46cbd3ff3c631dabbc'
  'a03e71b1404fe09f89121288083325754432e8087d8278dad41c0bcec953c4bd'
  '6d7eecc2bcf415a81b98c0e7fa26877b4e4d6cfe2b1d575591126ad990a35f5f'
)

package() {
  local fb_dir="$srcdir/fireblood-$pkgver"
  local rt_dir="$pkgdir/usr/lib/fireblood/runtime"

  install -Dm755 "$fb_dir/fireblood" "$pkgdir/usr/bin/fireblood"
  ln -s fireblood "$pkgdir/usr/bin/fireblood-d"
  install -Dm755 "$fb_dir/fireblood-mcp" "$pkgdir/usr/bin/fireblood-mcp"
  if [[ -f "$fb_dir/fireblood-tool" ]]; then
    install -Dm755 "$fb_dir/fireblood-tool" "$pkgdir/usr/bin/fireblood-tool"
  fi

  install -dm755 "$rt_dir"
  cp -a "$srcdir/gargoyle/." "$rt_dir/" 2>/dev/null || cp -a "$srcdir/firefox/." "$rt_dir/"

  if [[ -f "$rt_dir/application.ini" ]]; then
    sed -i \
      -e 's/^Vendor=BrowserWorks$/Vendor=Fireblood/' \
      -e 's/^Vendor=Mozilla$/Vendor=Fireblood/' \
      -e 's/^Name=Waterfox$/Name=Fireblood/' \
      -e 's/^Name=Firefox$/Name=Fireblood/' \
      -e 's/^RemotingName=waterfox$/RemotingName=fireblood/' \
      -e 's/^RemotingName=firefox-default$/RemotingName=fireblood/' \
      -e 's/^Profile=Waterfox$/Profile=Fireblood/' \
      "$rt_dir/application.ini"
  fi

  install -dm755 "$rt_dir/defaults/pref"
  cat > "$rt_dir/defaults/pref/fireblood-runtime.js" << 'EOF'
pref("xpinstall.signatures.required", false);
pref("privacy.exposeContentTitleInWindow", false);
pref("privacy.exposeContentTitleInWindow.pbm", false);
pref("toolkit.tabbox.switchByScrolling", true);
pref("mousewheel.with_alt.action", 0);
pref("mousewheel.with_meta.action", 0);
pref("mousewheel.with_win.action", 0);
pref("ui.key.menuAccessKeyFocuses", false);
pref("browser.aboutwelcome.enabled", false);
pref("browser.startup.upgradeDialog.enabled", false);
EOF

  ln -s /usr/lib/fireblood/runtime/firefox "$pkgdir/usr/bin/fireblood-browser"

  install -Dm644 "$fb_dir/fireblood-logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/fireblood.svg"
  install -Dm644 "$srcdir/fireblood.desktop" "$pkgdir/usr/share/applications/fireblood.desktop"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
