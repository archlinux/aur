# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=valvefm-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Vintage FM radio TUI for radio-browser.info stations"
arch=('x86_64' 'aarch64')
url="https://github.com/zorig/valvefm"
license=('MIT')
depends=('alsa-lib' 'glib2' 'glibc' 'gtk3' 'libayatana-appindicator')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zorig/valvefm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64-valvefm::${_dl}/valvefm-linux-amd64"
            "${pkgname}-${pkgver}-x86_64-valvefm-tui::${_dl}/valvefm-tui-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64-valvefm::${_dl}/valvefm-linux-arm64"
            "${pkgname}-${pkgver}-aarch64-valvefm-tui::${_dl}/valvefm-tui-linux-arm64")
sha256sums=('1126322e2cc8d165adc4c792eeb195717de2bcc7b39be1ce77959d78e87ef685')
sha256sums_x86_64=('2adb083f5cdeee835fd61dfa4ae6ccff2596aced16c274c2b54c9515888a7cfc'
                   '11091544572c7d7efdb6d96a0be17eac6f4a4f37b8de3fe720f865a21edc855d')
sha256sums_aarch64=('c2c7bb569297b9f0617fa8f3414f9626ec3cdadad1fd410bcf7b8dd9fac82827'
                    'b99a0b0c555570dbf40bd0b3ae267aa670003215d244a7e6731620324acad631')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-valvefm" "${pkgdir}/usr/bin/valvefm"
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-valvefm-tui" "${pkgdir}/usr/bin/valvefm-tui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
