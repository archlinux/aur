# Maintainer: Antoine Lubineau <antoine@lubignon.info>
pkgname=pqscan
pkgver=0.1.0
pkgrel=1
pkgdesc="Post-Quantum Cryptographic Vulnerability Scanner"
arch=('x86_64')
url="https://github.com/Hacker21-punk/pqscan"
license=('Apache-2.0')
makedepends=('git' 'go')
source=("${pkgname}::git+${url}#tag=v${pkgver}")
b2sums=('7c89754ae4736bde19434764a0439e8e6cef53d6af227096ca1bd4b81834d2178cc12426aae54e555c353286f663380a754deb78c4d308818c1fee7a4cbdc5d2')

build() {
  cd "${srcdir}/${pkgname}"
  go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -ldflags "-linkmode external -extldflags \"${LDFLAGS}\"" \
    -o . ./...
}

package() {
  install -D -m 0755 -t "${pkgdir}/usr/bin" "${srcdir}/${pkgname}/${pkgname}"
  install -D -m 0644 -t "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" "${srcdir}/${pkgname}/LICENSE"
}
