# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Matthias Puchstein <matthias at puchstein dot dev>

# The recipe of the AUR package owlock-bin. The release workflow
# (.gitea/workflows/release.yml) copies it from the tag into the AUR
# repository and sets pkgver, pkgrel and b2sums there from the tarball it
# published; pkgver and b2sums=('SKIP') here are placeholders.
pkgname=owlock-bin
_pkgname=owlock
pkgver=0.3.0
pkgrel=1
pkgdesc='Wayland session locker (ext-session-lock-v1) and greetd greeter, with a direct DRM backend (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlock'
license=(GPL-3.0-or-later MIT)
# What the binary links (readelf -d: NEEDED), by the package that owns each
# library: glibc (libc, libm), libgcc (libgcc_s), mesa (libgbm), seatd
# (libseat), systemd-libs (libudev), libinput, pam, libxkbcommon; and
# libglvnd for libEGL.so.1, which the DRM backend loads with dlopen. libdrm,
# expat, libsystemd, libevdev, mtdev, libwacom, audit and glib come through
# those. Wayland is not linked: owlock speaks the protocol itself.
depends=(glibc libgcc mesa seatd systemd-libs libinput pam libxkbcommon libglvnd)
optdepends=('greetd: to run owlock greeter as the login screen'
            'niri: a compositor with ext-session-lock-v1 to lock'
            'mangowm: a compositor with ext-session-lock-v1 to lock'
            'otf-geist-mono-nerd: the theme font, found without configuration'
            'swaylock: a fallback locker, as fallback = ["swaylock", "-f"] in owlock.toml')
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=(etc/pam.d/owlock)
# A prebuilt binary has no debug sources to split into owlock-bin-debug.
options=(!debug)
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$CARCH-linux.tar.gz")
b2sums=('29a8478ae4808b13bf3713a99a3895225eca1855f1364a11c50fdd7e3ff1807088ec63b7a76d4c79afb3760f7d5f7ac23fa68724b62cecafd7dfa3fb6cf6ab5a')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 owlock "$pkgdir/usr/bin/owlock"
  # The locker as a user unit: `systemctl --user start owlock@NAME` locks.
  install -Dm644 owlock@.service "$pkgdir/usr/lib/systemd/user/owlock@.service"
  # The PAM service, with its account line; root's, and writable by root only.
  install -Dm644 owlock.pam "$pkgdir/etc/pam.d/owlock"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE Apex-MIT.txt THIRD-PARTY-NOTICES.txt
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md SECURITY.md LOCKER.md GREETER.md DIRECT-GREETER.md
  # No /etc/xdg/owlock/owlock.toml: that file is the administrator's, and
  # without it owlock finds the theme font where otf-geist-mono-nerd puts it.
}
