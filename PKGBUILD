# Maintainer: Javier Tia <floss@jetm.me>

# Upstream's own linux-x86_64 release tarball, installed as shipped. It bundles a
# Ladybird browser-engine runtime (libexec/tgk/runtime, 155 libraries) that
# upstream builds from a pinned Ladybird commit with vcpkg inside an Ubuntu
# container, so it is not something makepkg can rebuild from source here.
#
# bin/ and libexec/tgk/ stay siblings under /usr, the same pair upstream's own
# .deb installs, because tg locates its runtime relative to its own path.
#
# depends= lists the sonames the bundle does not ship (readelf NEEDED over every
# ELF file in the tarball). ca-certificates, fontconfig and ttf-liberation come
# from upstream's .deb Depends: they are read at run time and do not show up in
# NEEDED. topgit also installs /usr/bin/tg, as the .deb's Conflicts records.
_pkgname=tgk
pkgname=tgk-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Render images, web pages and charts inline in the terminal'
arch=('x86_64')
url='https://github.com/terminal-graphics/tgk'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libatomic' 'libdrm' 'libpipewire'
         'libpulse' 'vulkan-icd-loader' 'ca-certificates' 'fontconfig'
         'ttf-liberation')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" 'topgit')
# Prebuilt vendor binaries: stripping can break them.
options=('!strip')
source=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('b2ec90f67a7fba18fb4f71813334d36d8ea070726868f2d1a15c0413aac9a02a')

package() {
  cd "${_pkgname}-${pkgver}-linux-x86_64"

  install -Dm755 bin/tg "${pkgdir}/usr/bin/tg"

  install -dm755 "${pkgdir}/usr/libexec"
  cp -a libexec/tgk "${pkgdir}/usr/libexec/tgk"

  install -Dm644 share/bash-completion/completions/tg \
    "${pkgdir}/usr/share/bash-completion/completions/tg"
  install -Dm644 share/zsh/site-functions/_tg \
    "${pkgdir}/usr/share/zsh/site-functions/_tg"
  install -Dm644 share/fish/vendor_completions.d/tg.fish \
    "${pkgdir}/usr/share/fish/vendor_completions.d/tg.fish"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
