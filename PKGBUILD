# Maintainer: Junho <jjunho@gmail.com>
pkgname=kr-bank-guard
pkgver=1.0.0
pkgrel=1
pkgdesc="Minimal GTK4 GUI and CLI toggle for Korean banking security daemons (ASTx, Delfino G3)"
arch=('any')
url="https://aur.archlinux.org/packages/kr-bank-guard"
license=('MIT')
depends=(
  'gtk4'
  'polkit'
  'procps-ng'
  'python'
  'python-gobject'
)
optdepends=(
  'ahnlab-safe-transaction-bin: AhnLab Safe Transaction (ASTx) daemon'
  'delfino-g3-bin: Wizvera WizIN-Delfino G3 certificate client'
)
source=(
  'kr-bank-guard'
  'locales.json'
  'kr-bank-guard.desktop'
  'LICENSE'
)
sha256sums=(
  '0093c41446a0c9e20f3bcfa1ec0aba93e8fc5b9755614ed302131ec8d4a34f2d'
  '9f7537facbc500adb4e39565904d9839917cd05df2628dac5d2d06567b248618'
  '1df25bf31bb1c5f2a983c1bc8e84d632f0720d65811398860d5ac5e931630e0c'
  '6d6d6826bbab9d97ecd178b329f24a4fe1c670911728fa83d2fccd3670e2e9ef'
)

package() {
  install -Dm755 "${srcdir}/kr-bank-guard" "${pkgdir}/usr/bin/kr-bank-guard"
  install -Dm644 "${srcdir}/locales.json" "${pkgdir}/usr/share/${pkgname}/locales.json"
  install -Dm644 "${srcdir}/kr-bank-guard.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
