# Maintainer: Igor Deyashkin <igor_deyawka@mail.ru>

pkgname="git-igitt-bin"
pkgdesc="Interactive Git terminal application to browse and visualize Git history graphs in a comprehensible way, following different branching models."
pkgver="0.2.1"
_pkgvertag=v${pkgver}
pkgrel=1
url="https://github.com/mlange-42/git-igitt"
license=('MIT')
source=(
    "https://github.com/mlange-42/git-igitt/releases/download/${_pkgvertag}/git-igitt-${_pkgvertag}-linux-amd64.tar.gz"
    "https://raw.githubusercontent.com/mlange-42/git-igitt/${_pkgvertag}/LICENSE"
    )
sha256sums=('28af6d75a889854941427534a822a2a7ab7bc5a9f15cb9ac626fc2b787001934'
            'ac572723009f6bfd4ae3fc2df3bc7bf86a705793ce5dee704502ef80619faff4')
arch=("x86_64")
depends=(zlib glibc libgcc)
conflicts=(git-igitt)
provides=(git-igitt)

package() {
  mkdir -p ${pkgdir}/usr/bin
  install -m 755 git-igitt ${pkgdir}/usr/bin/
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
