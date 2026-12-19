# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Fabio Di Giorgio <ravnos at duck dot com>
pkgname=fake-systemd-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='systemctl and journalctl compatibility layer for systems without systemd (prebuilt static binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/0cool-f/fake-systemd'
license=('GPL-3.0-or-later')
provides=('fake-systemd' 'systemctl')
# The version bound leaves out the unversioned systemd that Artix's artix-archlinux-support provides.
conflicts=('fake-systemd' 'systemd>0')
options=('!strip' '!debug')
source_x86_64=("https://github.com/0cool-f/fake-systemd/releases/download/v$pkgver/fake-systemd-$pkgver-x86_64-linux-musl.tar.gz")
source_aarch64=("https://github.com/0cool-f/fake-systemd/releases/download/v$pkgver/fake-systemd-$pkgver-aarch64-linux-musl.tar.gz")
sha256sums_x86_64=('107a92d761e22e266b9944b99e847d3d17db39abf6e7b19ecfdcfeacd492309c')
sha256sums_aarch64=('17e94c9dc7ea4b06cbbd1c3aaaa72586acc591dcf43cbfef2b1b691e9c9d1f63')

package() {
    case $CARCH in
        x86_64) _target=x86_64-linux-musl ;;
        aarch64) _target=aarch64-linux-musl ;;
    esac
    cd "fake-systemd-$pkgver-$_target"
    install -Dm755 fake-systemd -t "$pkgdir/usr/bin"
    ln -s fake-systemd "$pkgdir/usr/bin/systemctl"
    ln -s fake-systemd "$pkgdir/usr/bin/journalctl"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
