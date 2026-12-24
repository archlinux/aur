# Maintainer: Vladimir Tsanev <tsachev at gmail dot com>
# Slimbook hardware quirks for the i8042 keyboard (e.g. EVO and Creative laptops).
# Source: upstream main, commit 38d06c3. Upstream has no tags; the version is the one of Slimbook's own Arch packages.
pkgbase=slimbook-hardware-quirks
pkgname=('slimbook-quirk-i8042-reset' 'slimbook-quirk-i8042-wakeup')
pkgver=1.2
pkgrel=1
pkgdesc="Slimbook hardware quirks for the i8042 keyboard"
arch=('any')
url="https://github.com/Slimbook-Team/slimbook-hardware-quirks"
# stated in debian/copyright on the debian/* branches
license=('GPL-2.0-or-later')
makedepends=('git')
source=("$pkgbase::git+$url.git#commit=38d06c36c771b5e8ab3c197ce4b81790dfbb4650")
sha256sums=('SKIP')

package_slimbook-quirk-i8042-reset() {
  pkgdesc="Slimbook quirk: re-attach the keyboard after s2idle, fixes a stuck keyboard on resume"
  changelog=CHANGELOG
  depends=('sh' 'systemd')

  cd "$pkgbase"
  install -Dm755 i8042-reset/slimbook-i8042-reset \
    "$pkgdir/usr/lib/systemd/system-sleep/slimbook-i8042-reset"
}

package_slimbook-quirk-i8042-wakeup() {
  pkgdesc="Slimbook quirk: do not let the keyboard wake the laptop, fixes spurious wake-ups"
  changelog=CHANGELOG
  depends=('systemd')

  cd "$pkgbase"
  install -Dm644 i8042-wakeup/99-z-slimbook-i8042-wakeup.rules \
    "$pkgdir/usr/lib/udev/rules.d/99-z-slimbook-i8042-wakeup.rules"
}
