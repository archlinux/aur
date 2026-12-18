# Maintainer: Jbsco <https://github.com/Jbsco>
#
# paceNotes from its release tarball: service, page, command, bridge program and user unit.
# packaging/aur.sh sets pkgver and sha256sums for each release.
pkgname=pace-notes-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Local dashboard for sim rally practice: seat time, stage runs, telemetry traces and rally results'
arch=('any')
url='https://github.com/Jbsco/paceNotes'
license=('GPL-3.0-or-later')
depends=('python>=3.11' 'util-linux')
provides=('pace-notes')
conflicts=('pace-notes')
install=pace-notes-bin.install
source=("https://github.com/Jbsco/paceNotes/releases/download/v${pkgver}/pace-notes-v${pkgver}.tar.gz")
sha256sums=('09b349a7f47ab0965feb891b7881bc60d13acfd6077448415d7127dec19fe70b')

package() {
    cd "${srcdir}/pace-notes-v${pkgver}"
    install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
    cp -r lib/pace-notes "${pkgdir}/usr/lib/pace-notes"
    printf 'aur %s\n' "${pkgname}" > "${pkgdir}/usr/lib/pace-notes/SOURCE"
    ln -s /usr/lib/pace-notes/pace-notes "${pkgdir}/usr/bin/pace-notes"
    install -Dm644 share/systemd/pace-notes.service "${pkgdir}/usr/lib/systemd/user/pace-notes.service"
    install -Dm644 share/doc/install.md "${pkgdir}/usr/share/doc/pace-notes/install.md"
    install -Dm644 share/licenses/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
