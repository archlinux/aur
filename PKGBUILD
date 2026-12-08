# Maintainer: Geequlim
pkgname=t3-code-cli-bin
pkgver=0.1.15
pkgrel=1
pkgdesc='Self-contained T3 Code server and command-line interface'
arch=('x86_64' 'aarch64')
url='https://github.com/Geequlim/aur-packages/tree/main/packages/t3-code-cli-bin'
license=('MIT')
depends=('glibc' 'gcc-libs')
options=('!strip')
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/pingdotgg/t3code/v${pkgver}/LICENSE")
sha256sums=('935d8f2af0c703f9c39517ee57cc4930b19d02d533be930b63f0e82f93614b43')
source_x86_64=("https://github.com/pingdotgg/t3code/releases/download/v${pkgver}/t3-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('ea80913cdfb6c823614cac110dc86b32dc7a9fb3369cedacea029ef08414e7a4')
source_aarch64=("https://github.com/pingdotgg/t3code/releases/download/v${pkgver}/t3-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('e7dc5bb8d5fd0059fbca314810fd12e5e42b65f4222514059e6cd1b8c4670015')

package() {
  local upstream_arch
  case "$CARCH" in
    x86_64) upstream_arch=x64 ;;
    aarch64) upstream_arch=arm64 ;;
  esac

  install -d "$pkgdir/opt/$pkgname" "$pkgdir/usr/bin"
  cp -a "$srcdir/t3-${pkgver}-linux-${upstream_arch}/." "$pkgdir/opt/$pkgname/"
  ln -s "/opt/$pkgname/t3" "$pkgdir/usr/bin/t3"
  install -Dm644 "$srcdir/LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
