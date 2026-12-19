# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=ghidra-extension-symbolic-summary-z3
pkgver=1
pkgrel=1
pkgdesc="Z3-backed symbolic execution summaries for Ghidra (installs the bundled extension)"
arch=('any')
url="https://github.com/NationalSecurityAgency/ghidra"
license=('Apache-2.0')
depends=('ghidra')
source=('update-extension'
        'ghidra-extension-symbolic-summary-z3.hook'
        'ghidra-extension-symbolic-summary-z3-disable.hook')
sha256sums=('e2b440e926a8ecc5e4b06e9257ee3270269fdf6da7eb163958767d30b51ef72d'
            '84c840363988c62610b3d9b6769a96c2735c7ecf70df12e56870782acefe0c91'
            '10d0286de054b6b9206adf19c147add7c2a70263581f23a3eb20e8d7164604e4')

# No latestver(): ghidra owns both the extension code and its version, and the hook
# always installs whatever ghidra currently ships, so there is no upstream version
# of this package's own to track.

package() {
  install -Dm755 update-extension "${pkgdir}/usr/share/${pkgname}/update-extension"
  install -Dm644 "${pkgname}.hook" "${pkgdir}/usr/share/libalpm/hooks/${pkgname}.hook"
  install -Dm644 "${pkgname}-disable.hook" "${pkgdir}/usr/share/libalpm/hooks/${pkgname}-disable.hook"
}
