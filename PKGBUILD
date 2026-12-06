# Maintainer: Elven Inquisition <no.one.expects@faerie.me>
# Contributor: Sich <little_sich@tuta.io>
# Contributor: Protesilaos Stavrou <info@protesilaos.com>, archjo
pkgname=ubuntu-mate-icon-themes
pkgver=26.10.0
pkgrel=1
pkgdesc='The official icon themes for Ubuntu MATE'
arch=('any')
url='https://launchpad.net/ubuntu-mate/'
license=('GPL3')
optdepends=('ubuntu-mate-themes: GTK2, GTK3, Unity and Metacity themes from Ubuntu MATE'
            'mate-icon-theme: MATE default icon theme')
groups=('mate-extra')
source=("https://mirrors.edge.kernel.org/ubuntu/pool/universe/u/ubuntu-mate-artwork/${pkgname}_${pkgver}_all.deb")
sha512sums=('6265a8d8765e749b21fcc8c9aac9d5d6fba1c26514ca0221cac6b9586e92e74624bd23de254c2a92f592f2b093d01473aaeb205cc3c81fb28fd2c348fbe79a60')
b2sums=('07273ee895263189d3c5db19956fea40daed7ceb2ddc07e538d5e2488085c690b96227be613f53ee4aed976d40cf316a18051961a3f5994e905ed3f049635b79')

package() {
    tar xf data.tar.zst
    mv usr $pkgdir/
}
