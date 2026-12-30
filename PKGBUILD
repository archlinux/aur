# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=lysithea
pkgver=0.1.1
pkgrel=1
pkgdesc='Wolfram Language kernel for Jupyter'
arch=('x86_64')
url='https://github.com/coxackie/lysithea'
license=('MIT')
conflicts=('jupyter-wolfram-language')
depends=('glibc' 'wolframengine>=15' 'zeromq')
makedepends=('python')
optdepends=('librsvg: render ListAnimate sequences of supported 2D plots as animated PNG'
            'python-jupyter-client: inspect registered kernels with the Jupyter CLI')
source=("$url/releases/download/v$pkgver/lysithea-$pkgver.tar.gz")
sha256sums=('a95562665dbd05a923cd4c36ed386761814087cd1c4435dadfaf24e2bf5705f4')

build() {
    cd "lysithea-$pkgver"
    rm -rf -- "${srcdir:?}/stage"
    python3 build.py --prefix /usr --destdir "$srcdir/stage" \
        --kernel /usr/bin/WolframKernel --rsvg-convert /usr/bin/rsvg-convert
}

package() {
    cd "lysithea-$pkgver"
    cp -a "$srcdir/stage/usr" "$pkgdir/"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md CONTRIBUTING.md
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/docs" docs/*.md docs/gaussian.ipynb docs/gaussian.webp
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/packaging" packaging/README.md
    ln -s "../../licenses/$pkgname/LICENSE" "$pkgdir/usr/share/doc/$pkgname/LICENSE"
}
