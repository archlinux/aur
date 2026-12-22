# Maintainer: agony <27015 at riseup dot net>

pkgname=rewindvm-bin
pkgver=0.20.0
pkgrel=1
pkgdesc='Deterministic Linux VMs you can scrub, rewind and fork (prebuilt)'
arch=('x86_64')
url='https://github.com/fzakaria/rewindvm'
license=('MIT AND GPL-2.0-only AND GPL-2.0-or-later AND GPL-3.0-or-later')
depends=('bash' 'coreutils')
makedepends=('patchelf')
optdepends=('gdb: debug a recorded run at any step'
            'nix: run Nix builds in the VM')
provides=("rewindvm=${pkgver}")
conflicts=('rewindvm' 'rewind')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/rewind-x86_64-linux.tar.gz")
sha256sums=('1212c43c51c1c026083e48d9adcc357c9973802d814dbd914474eacd61842197')

package() {
  cd rewind-x86_64-linux
  install -d "${pkgdir}"/usr/{bin,share} "${pkgdir}/usr/lib/${pkgname}/share"
  cp -a --no-preserve=ownership bin libexec "${pkgdir}/usr/lib/${pkgname}"
  cp -a --no-preserve=ownership share/rewind "${pkgdir}/usr/lib/${pkgname}/share"
  cp -a --no-preserve=ownership share/{bash-completion,fish,man,zsh} "${pkgdir}/usr/share"
  chmod 755 "${pkgdir}/usr/lib/${pkgname}/libexec/rewind"
  patchelf --remove-rpath "${pkgdir}/usr/lib/${pkgname}/libexec/rewind"
  ln -s "/usr/lib/${pkgname}/bin/rewind" "${pkgdir}/usr/bin/rewind"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
