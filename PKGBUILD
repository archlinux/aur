pkgname=legion-gui
pkgver=0.8.1.r0.a21c397
pkgrel=1
pkgdesc='Read-only desktop viewer for Legion SQLite projects'
arch=('any')
url='https://gitlab.com/kalilinux/packages/legion'
license=('GPL-3.0-or-later')
depends=('python' 'python-pyqt6' 'qt6-svg')
source=('viewer.py' 'legion-gui.desktop' 'legion-gui.svg' 'legion-upstream.LICENSE')
sha256sums=(cdfabcb7dbcfdc047e1e880709ac0ffa0e68afa61cc5f7be6416286f5752f422 e5ef5146c07e041466a32d5a2d2907d0fd5bc1c249a2d99fb203b30d4697e624 542829563563cf7f464a18d719864295bcab518d879618ba81c47aba92b5a122 8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903)

package() {
    install -Dm755 viewer.py "$pkgdir/usr/share/legion-gui/viewer.py"
    install -Dm644 legion-gui.svg "$pkgdir/usr/share/legion-gui/legion-gui.svg"
    install -Dm644 legion-gui.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/legion-gui.svg"
    install -Dm644 legion-gui.desktop "$pkgdir/usr/share/applications/legion-gui.desktop"
    install -Dm644 legion-upstream.LICENSE "$pkgdir/usr/share/licenses/legion-gui/LICENSE"
    install -d "$pkgdir/usr/bin"
    ln -s ../share/legion-gui/viewer.py "$pkgdir/usr/bin/legion-gui"
}
