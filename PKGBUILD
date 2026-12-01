# Maintainer: Foresight Labs <hi@nodecode.ai>

pkgname=nodecode-bin
pkgver=0.1.19
_build=c4e35b465
pkgrel=1
pkgdesc='Open-source AI coding agent written in Common Lisp (live SBCL image)'
arch=('x86_64')
url='https://nodecode.ai/'
license=('MIT')
depends=('glibc' 'openssl-3' 'sqlite' 'ca-certificates' 'git' 'python')
optdepends=('python-pillow: table images drawn by the channel cells')
provides=('nodecode')
conflicts=('nodecode')
# The executable is an SBCL runtime with its core appended: stripping it
# removes the core, so it must stay as shipped.
options=('!strip' '!debug')
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/nodecode-ai/nodecode/v${pkgver}/LICENSE")
source_x86_64=("https://github.com/nodecode-ai/nodecode/releases/download/v${pkgver}/nodecode-${_build}-x86_64-linux.tar.gz")
sha256sums=('74c3dd756dde04310ebc7b534cc23b9c06f0fb0d833e475e826cc9f97169ded1')
sha256sums_x86_64=('ef9f4884071cf97c7100328ef2aa2ff1d8e33418f6f890105c9f3d53250103b0')

package() {
  cd "nodecode-${_build}-${CARCH}-linux"

  install -Dm755 nodecode "${pkgdir}/opt/nodecode/nodecode"
  cp -a --no-preserve=ownership src "${pkgdir}/opt/nodecode/src"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/nodecode/nodecode "${pkgdir}/usr/bin/nodecode"

  install -Dm644 README.txt "${pkgdir}/usr/share/doc/${pkgname}/README.txt"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
