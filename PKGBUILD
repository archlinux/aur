# Maintainer: chenpi11 <chenpi11@users.noreply.github.com>
pkgname=sub-store-front-end-bin
pkgver=2.35.0
pkgrel=1
pkgdesc='Sub-Store Progressive Web App'
arch=('any')
url='https://github.com/sub-store-org/Sub-Store-Front-End'
license=('GPL-3.0-only')
depends=()
makedepends=()
provides=('sub-store-front-end')
conflicts=('sub-store-front-end' 'sub-store-front-end-git')
source=("dist-$pkgver.zip::$url/releases/download/$pkgver/dist.zip"
        "LICENSE-$pkgver::$url/raw/$pkgver/LICENSE")
sha256sums=('c0b842533c716e1af39185a536c8c2977f1b96a811b8e99ee9aac3103e033e32'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
    # Install web app files
    install -dm755 "$pkgdir/usr/share/sub-store-front-end"
    cp -r "$srcdir/dist"/* "$pkgdir/usr/share/sub-store-front-end/"

    # Install LICENSE
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

post_install() {
    echo '==> Sub-Store Front-End has been installed!'
    echo '==> Web app files are located at: /usr/share/sub-store-front-end/'
    echo '==> You can serve these files with any web server (nginx, apache, etc.)'
    echo '==> Backend: https://github.com/sub-store-org/Sub-Store'
}
