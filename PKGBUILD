# Maintainer: peshk0v <peshk0v@users.noreply.github.com>
#
# Prebuilt (Nuitka) bundle: nothing is compiled on the user's machine, and
# PySide6/Rust are not needed at all — the archive already carries the Qt
# runtime, the Rust core and nfqws2. The GitHub release also ships the same
# bundle as .deb/.rpm, produced by scripts/build_linux_bundle.sh.
pkgname=zapret-zen-bin
pkgver=3.1
pkgrel=1
pkgdesc="Desktop manager for zapret2/nfqws2 DPI bypass strategies, Telegram WS proxy and runtime updates (prebuilt bundle)"
arch=('x86_64')
url="https://github.com/peshk0v/Zapret-Zen"
license=('MIT')
depends=(
  'python'
  'procps-ng'
  'nftables'
  'polkit'
  'libglvnd'
  'libxkbcommon'
  'libxkbcommon-x11'
  'fontconfig'
  'freetype2'
  'dbus'
  'zlib'
  'luajit'
  'libnetfilter_queue'
  'libnfnetlink'
  'libmnl'
  'libcap'
)
provides=('zapret-zen')
conflicts=('zapret-zen' 'zapret-zen-beta-bin')
options=('!strip' '!debug')
install="$pkgname.install"

# Тег релиза может быть как `3.0`, так и `v3.0`: pkgver всегда без `v`,
# а `_tag` хранит точное имя тега. Job publish-aur обновляет обе переменные
# и подставляет sha256sums из SHA256SUMS.txt релиза.
_tag=3.1
_bundle="zapret-zen-$pkgver-linux-$CARCH"
_aursrc="$url/releases/download/$_tag/zapret-zen-v$pkgver-linux-$CARCH.tar.gz"

source=("$pkgname-$pkgver.tar.gz::$_aursrc")
sha256sums=('b3778bbfc8aba2635f5ddc16882e8b501f16d4c202f73b037ed5c06ff1b81877')

package() {
  cd "$srcdir"

  for required in \
    "$_bundle/zapret-zen" \
    "$_bundle/libexec/zapret-zen-privileged" \
    "$_bundle/org.zapretzen.policy" \
    "$_bundle/49-zapret-zen.rules" \
    "$_bundle/zapret-zen.desktop" \
    "$_bundle/ui_assets/icons/hicolor/256x256/apps/zapret-zen.png" \
    "$_bundle/ui_assets/icons/hicolor/scalable/apps/zapret-zen.svg"; do
    [[ -e "$required" ]] || { error "missing file in the release archive: $required"; return 1; }
  done

  install -d "$pkgdir/usr/lib/zapret-zen"
  cp -a "$_bundle/." "$pkgdir/usr/lib/zapret-zen/"

  # Обёртка повторяет раскладку .deb: бинарник запускается из /usr/lib,
  # поэтому sys.executable указывает на каталог с runtime/ и lib/.
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/zapret-zen" <<EOF
#!/bin/sh
export ZAPRET_ZEN_AUR_INSTALL=1
export ZAPRET_ZEN_AUR_PACKAGE="$pkgname"
exec /usr/lib/zapret-zen/zapret-zen "\$@"
EOF
  chmod 0755 "$pkgdir/usr/bin/zapret-zen"

  # Explicit AUR marker: the built-in updater must not replace package files.
  install -d "$pkgdir/usr/share/zapret-zen"
  printf 'pkgname=%s\nversion=%s\n' "$pkgname" "$pkgver" \
    > "$pkgdir/usr/share/zapret-zen/.aur-install"

  install -Dm755 "$_bundle/libexec/zapret-zen-privileged" \
    "$pkgdir/usr/libexec/zapret-zen/zapret-zen-privileged"
  install -Dm644 "$_bundle/org.zapretzen.policy" \
    "$pkgdir/usr/share/polkit-1/actions/org.zapretzen.policy"
  install -Dm644 "$_bundle/49-zapret-zen.rules" \
    "$pkgdir/usr/share/polkit-1/rules.d/49-zapret-zen.rules"
  install -Dm644 "$_bundle/zapret-zen.desktop" \
    "$pkgdir/usr/share/applications/zapret-zen.desktop"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "$_bundle/ui_assets/icons/hicolor/${size}x${size}/apps/zapret-zen.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/zapret-zen.png"
  done
  install -Dm644 "$_bundle/ui_assets/icons/hicolor/scalable/apps/zapret-zen.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/zapret-zen.svg"

  install -Dm644 "$_bundle/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [[ -f "$_bundle/THIRD_PARTY_NOTICES.md" ]]; then
    install -Dm644 "$_bundle/THIRD_PARTY_NOTICES.md" \
      "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
  fi

  install -d -m 0755 "$pkgdir/var/cache/zapret-zen"
}
