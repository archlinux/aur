# Maintainer: Lukas Grossar <lukas.grossar@gmail.com>
# Co-Maintainer: Matthias Loibl <mail@matthiasloibl.com>

pkgname=jsonnet-bundler-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="jsonnet package manager"
arch=('x86_64' 'aarch64')
url="https://github.com/jsonnet-bundler/jsonnet-bundler"
license=('Apache-2.0')
source_x86_64=("jb-v${pkgver}-x86_64::https://github.com/jsonnet-bundler/jsonnet-bundler/releases/download/v${pkgver}/jb-linux-amd64")
source_aarch64=("jb-v${pkgver}-aarch64::https://github.com/jsonnet-bundler/jsonnet-bundler/releases/download/v${pkgver}/jb-linux-arm64")
sha256sums_x86_64=('ae7ed05078a9ec163b3779458f758f052887df1d857b28e655d451059217c968')
sha256sums_aarch64=('72b2ea6cff026f02f6f0a2aeed6905733f7c77a2c17dd4ba70f38ab77e38d71d')

package() {
  install -Dm 755 "${srcdir}/jb-v${pkgver}-${CARCH}" "${pkgdir}/usr/bin/jb"
}
