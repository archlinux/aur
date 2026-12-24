# Maintainer: JohnChiao75 <johnchiao@outlook.com>
pkgname=l.o.v.e
pkgver=1.0.0
pkgrel=1
pkgdesc="Lightweight virtual environment"
arch=('any')
url="https://github.com/AstraKit-AI/L.O.V.E"
license=('MIT')
depends=('python' 'python-yaml')
makedepends=()
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('SKIP')   # 首次打包请运行 updpkgsums 生成真实校验和

package() {
  # 安装可执行文件；若希望命令名为 tfvm，把 venv-tool 改成 tfvm
  install -Dm755 "$srcdir/$pkgname-$pkgver/main.py" \
    "$pkgdir/usr/bin/lovectl"

  # 许可证（如果仓库里没有 LICENSE 文件，删掉这一行）
  install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
