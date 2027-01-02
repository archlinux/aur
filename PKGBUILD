# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
pkgname=bentwire-bin
_pkgname=bentwire
pkgver=0.20.2
pkgrel=1
pkgdesc='Desktop characters (Microsoft Agent and Office Assistant formats) for Wayland (release binaries)'
arch=(x86_64 aarch64)
url='https://github.com/mschabhuettl/bentwire'
license=('MIT OR Apache-2.0' 'LGPL-2.1-or-later' 'OFL-1.1')
depends=(alsa-lib curl glibc libgcc libxkbcommon)
optdepends=('espeak-ng: speech output')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=(!debug)
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ae39a13ed556146bf0254ab4ef4b8770be6e26c3b4a7404c4cc00be2ce282c2b')
sha256sums_aarch64=('2c486983af085dbfbd635bbf9c0397bae6112ce92d866718b7f624eb3733057d')

check() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-gnu"
  # The prebuilt binaries load and run here (glibc, libxkbcommon, alsa-lib).
  for b in bentwired bentwire bentwire-notify bentwire-mqtt; do
    ./"$b" --help >/dev/null
  done
  ./bentwire-convert 2>&1 | grep -q '^usage: bentwire-convert'
}

package() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 bentwired bentwire bentwire-convert bentwire-notify bentwire-mqtt -t "$pkgdir/usr/bin/"
  install -d "$pkgdir/usr/share/bentwire/characters"
  cp -r --no-preserve=ownership characters/builtin "$pkgdir/usr/share/bentwire/characters/"
  install -Dm644 packaging/dbus/org.bentwire.Agent.service -t "$pkgdir/usr/share/dbus-1/services/"
  install -Dm644 packaging/systemd/{bentwired,bentwire-notify,bentwire-mqtt}.service \
    -t "$pkgdir/usr/lib/systemd/user/"
  install -d "$pkgdir/usr/share/bentwire/clients"
  cp -a --no-preserve=ownership clients/{shell,claude-code,git,systemd} \
    "$pkgdir/usr/share/bentwire/clients/"
  rm "$pkgdir"/usr/share/bentwire/clients/*/test.sh
  install -Dm755 hardware-test.sh -t "$pkgdir/usr/share/bentwire/"
  sed 's|%h/.local/share/bentwire/systemd/|/usr/share/bentwire/clients/systemd/|' \
    clients/systemd/bentwire-failure@.service >bentwire-failure@.service
  install -Dm644 bentwire-failure@.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 man/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE fonts/LICENSE-LGPL-2.1.txt fonts/LICENSE-OFL-1.1.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
  # The fonts' copyright notices (OFL-1.1 section 2).
  install -Dm644 fonts/README.md "$pkgdir/usr/share/licenses/$pkgname/README-fonts.md"
}
