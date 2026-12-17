# Maintainer: insmtr <insmtr@insmtr.cn>
pkgname=betop-xinput-keepalive
pkgver=1.0.0
pkgrel=1
pkgdesc='Keep BEITONG (Betop) KP40 wireless receivers in XINPUT mode on Linux'
arch=('any')
url="https://aur.archlinux.org/packages/${pkgname}"
license=('MIT')
depends=('python' 'systemd')
source=("${pkgname}.py"
        "${pkgname}.service"
        "70-${pkgname}.rules"
        'LICENSE')
sha256sums=('1043e6535b95a2620cd3f058c1f3e657e3e6cc79cb7b99de72e76fde47129555'
            '544b9e5a87944c1a5d1885034b996c6910be64344ca4d2d72db0715f9804aacc'
            '7c39e1ad47ccd35128377c992181e9cf892fe457c0ed6e2787acea1c36abbb26'
            '3e9adbcf4e688db3f7493fbdfe70727bf7bfa0eb26ec65bb1891373eec6f7213')

package() {
  install -Dm755 "${pkgname}.py" "${pkgdir}/usr/lib/${pkgname}/${pkgname}"
  install -Dm644 "${pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
  install -Dm644 "70-${pkgname}.rules" "${pkgdir}/usr/lib/udev/rules.d/70-${pkgname}.rules"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
