# Maintainer: ilija <your-email@example.com>
pkgname=ultralog-bin
pkgver=4.1.0
pkgrel=1
pkgdesc="UltraLog: ClassicMiniDIY's prebuilt binary log viewer (prebuilt, from GitHub releases)"
arch=('x86_64')
url="https://github.com/ClassicMiniDIY/UltraLog"
license=('GPL')
source=("ultralog-linux.tar.gz::https://github.com/ClassicMiniDIY/UltraLog/releases/download/v${pkgver}/ultralog-linux.tar.gz" "license.txt")
sha256sums=('201f9cc324e48c4125aaf273b50d84a6b7a1f4696fe3290ba0aa3862e02fead0'
            '3f858cff307f910257cb3c18627e8f40443db1b89bc1344dc27a6506933842d9')

package() {
    tar -xzf "$srcdir/ultralog-linux.tar.gz" -C "$srcdir"
    install -Dm755 "$srcdir/ultralog-linux" "$pkgdir/usr/bin/ultralog"
}

