# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=fabgui
pkgver=0.r79.ge811400
pkgrel=1
pkgdesc='Desktop frontend for browsing and downloading an owned Epic Games Fab library'
arch=('any')
url='https://github.com/TheAssFoundation/FabGUI'
license=('AGPL-3.0-or-later' 'MIT')
depends=('bash' 'curl' 'ffmpeg' 'hicolor-icon-theme' 'python' 'systemd' 'webkit2gtk-4.1')
optdepends=('chromium: desktop application window')
_commit=e811400cbcf10409eaea96ffdd3cfc9201767ec0
source=("fabgui-e811400.tar.gz::https://codeload.github.com/TheAssFoundation/FabGUI/tar.gz/$_commit"
        'fabgui' 'fabgui.desktop' 'fabgui.service' 'state-dir.patch' 'README.Arch')
sha256sums=('f92ce7201155ee4ca9a2a4cdb6a24973e44f6ff3bc968a922848c4948a82dde3'
            'cdf07e7e19866e8ee7569ef3fcb441c6b896ccb5d1b1097dad8111b3591a00bd'
            '5b399b5fb99fbbfd04edf75c2bdc37c5704bda3e6060beb372c36f284245cde4'
            '086eb7a8317c4d36093921123557a717cc62f0a85c61cdfaa6374c0b206c31ac'
            'a5fe94431689469afc6ed2b3fcbc12a156651f22c4e7f16fcbc8562e5b51bce1'
            '3a9dead823a455b40e27003171c58e48774701a590a66321a585f05489486901')

prepare() {
    cd "FabGUI-$_commit"
    patch -Np1 -i "$srcdir/state-dir.patch"
}

package() {
    cd "FabGUI-$_commit"
    install -Dm644 server.py "$pkgdir/usr/lib/fabgui/server.py"
    install -Dm755 fabgui-app "$pkgdir/usr/lib/fabgui/fabgui-app"
    cp -r static "$pkgdir/usr/lib/fabgui/"
    install -Dm755 "$srcdir/fabgui" "$pkgdir/usr/bin/fabgui"
    install -Dm644 "$srcdir/fabgui.service" "$pkgdir/usr/lib/systemd/user/fabgui.service"
    install -Dm644 "$srcdir/fabgui.desktop" "$pkgdir/usr/share/applications/fabgui.desktop"
    install -Dm644 static/icons/fabgui.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/fabgui.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 static/liquidGL/LICENSE "$pkgdir/usr/share/licenses/$pkgname/liquidGL-LICENSE"
    install -Dm644 "$srcdir/README.Arch" "$pkgdir/usr/share/doc/$pkgname/README.Arch"
}
