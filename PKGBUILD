# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=bark-and-bake
pkgver=0.r36.g16886a4
pkgrel=1
pkgdesc='Local image-to-3D workspace for separately installed AMD ROCm models and backends'
arch=('any')
url='https://github.com/TheAssFoundation/BarkAndBake'
license=('GPL-3.0-only' 'MIT')
depends=('bash' 'coreutils' 'python' 'python-fastapi' 'python-gradio=6.32.0'
         'python-numpy' 'python-pillow' 'python-scipy' 'systemd' 'uvicorn')
optdepends=('blender: optional TRELLIS.2 geometry finishing'
            'libnotify: desktop completion notifications')
_commit=16886a487b32be18964d2666e63e89cd9390d519
source=("bark-and-bake-16886a4.tar.gz::https://codeload.github.com/TheAssFoundation/BarkAndBake/tar.gz/$_commit"
        'bark-and-bake' 'README.Arch' 'loopback.patch')
sha256sums=('bee8946c2e0b9411a723db62c240468117df3414e434272047bc8f2f8176f933'
            '6ce5c9dd552576b5f31caac24ceec9fd4116027127273b451f833175eb22c9a6'
            '46e084f1156d52e5c10425ff216e40828476146e8db5fb4e8ccf7a6d872e94fd'
            '56fa82597b759557abc7fefaeb213dab4a11ae1ad25cb59349e428aa2d592bca')

prepare() {
    cd "BarkAndBake-$_commit"
    patch -Np1 -i "$srcdir/loopback.patch"
}

package() {
    cd "BarkAndBake-$_commit"
    install -d "$pkgdir/usr/lib/$pkgname" "$pkgdir/usr/share/doc/$pkgname"
    cp -r bark_and_bake hy3dpaint scripts tools "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 "$srcdir/bark-and-bake" "$pkgdir/usr/bin/bark-and-bake"
    install -Dm644 LICENSES/GPL-3.0-only.txt "$pkgdir/usr/share/licenses/$pkgname/GPL-3.0-only.txt"
    install -Dm644 "$srcdir/README.Arch" "$pkgdir/usr/share/doc/$pkgname/README.Arch"
    cp -r README.md docs patches "$pkgdir/usr/share/doc/$pkgname/"
}
