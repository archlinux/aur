pkgname=v6emul-bin
pkgver=1.0.5
pkgrel=1
_date=2026.10.22
pkgdesc="Command-line emulator for the Vector-06C Soviet PC. Binary release"
arch=('x86_64')
url="https://github.com/parallelno/v6emul"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=("v6emul=${pkgver}")
conflicts=('v6emul')
options=('!strip' '!debug')
_archive="v6emul-${_date}-linux-x86_64"
source=("${_archive}.tar.gz::${url}/releases/download/v${pkgver}/${_archive}.tar.gz"
        "v6emul-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2b994e09be6204ab23feff443cc81498184baecf829837b947ad1ee925183287'
            '158fb9d70babd02bbb08c1202611914640ca5c9ddc87e013434bc48877ae90a4')

package() {
  install -Dm755 "${srcdir}/v6emul" "${pkgdir}/usr/bin/v6emul"

  cd "v6emul-${pkgver}"
  install -Dm644 -t "${pkgdir}/usr/share/v6emul/boot/" res/boot/*
  install -Dm644 -t "${pkgdir}/usr/share/v6emul/fdd/" res/fdd/*
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
