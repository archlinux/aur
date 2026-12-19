# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=ghidra-extension-jython
pkgver=1
pkgrel=1
pkgdesc="Jython 2.x scripting for Ghidra (installs the bundled extension)"
arch=('any')
url="https://github.com/NationalSecurityAgency/ghidra"
license=('Apache-2.0')
depends=('ghidra')
source=('update-extension'
        'ghidra-extension-jython.hook'
        'ghidra-extension-jython-disable.hook')
sha256sums=('edec9af2bc30b7bdcaa1b4ff8e96a945d10ea17b6862d2fdc126b22d816cda5d'
            '8ef30652441b364c18e1805a8723effe22696609d02d7416a2b3ec0006cf6bbf'
            '72451b0b50d6056e6a1695973374f9d2c2548eafd5826f366b0a96c32315f561')

# No latestver(): ghidra owns both the Jython code and its version, and the hook
# always installs whatever ghidra currently ships, so there is no upstream
# version of this package's own to track.

package() {
  install -Dm755 update-extension "${pkgdir}/usr/share/ghidra-extension-jython/update-extension"
  install -Dm644 ghidra-extension-jython.hook "${pkgdir}/usr/share/libalpm/hooks/ghidra-extension-jython.hook"
  install -Dm644 ghidra-extension-jython-disable.hook "${pkgdir}/usr/share/libalpm/hooks/ghidra-extension-jython-disable.hook"
}
