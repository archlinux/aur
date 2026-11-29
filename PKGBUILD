# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-git
pkgver=r0.0.0
pkgrel=1
pkgdesc="TwilightMC launcher (git)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib')
makedepends=('cargo' 'rust' 'npm' 'git')
provides=('twilightmc')
conflicts=('twilightmc' 'twilightmc-bin')
source=("twilightmc::git+https://github.com/BlackCatOfficialytb/TwilightMC-OSS.git" "twilightmc-tangled::git+https://tangled.org/BlackCatOfficialytb/TwilightMC-OSS.git")
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/twilightmc"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/twilightmc" || cd "$srcdir/twilightmc-tangled"
  git remote set-url origin https://github.com/BlackCatOfficialytb/TwilightMC-OSS.git || true
  git remote add tangled https://tangled.org/BlackCatOfficialytb/TwilightMC-OSS.git 2>/dev/null || git remote set-url tangled https://tangled.org/BlackCatOfficialytb/TwilightMC-OSS.git || true
}

build() {
  cd "$srcdir/twilightmc" || cd "$srcdir/twilightmc-tangled"
  npm --prefix crates/twilight-ui/ui ci --ignore-scripts
  npm --prefix crates/twilight-ui/ui rebuild esbuild || true
  npm --prefix crates/twilight-ui/ui run build
  cargo build --release -p twilight-cli -p twilight-ui
}

package() {
  cd "$srcdir/twilightmc" || cd "$srcdir/twilightmc-tangled"
  install -Dm755 target/release/twilight "$pkgdir/usr/bin/twilight"
  install -Dm755 target/release/twilight-ui "$pkgdir/usr/bin/twilight-ui"
  if [ -f README.md ]; then install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"; fi
  if [ -f LICENSE.md ]; then install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"; fi
}
