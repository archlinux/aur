# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-atom
_pkgname=atom
pkgver=1.0.0
pkgrel=1
pkgdesc='Identity and authorization service with JWT/API-key auth, RBAC/ABAC, and audit logs'
arch=(x86_64 aarch64)
url="https://github.com/absmach/$_pkgname"
license=(Apache-2.0)
depends=(bash gcc-libs glibc)
makedepends=(cmake perl protobuf rust)
# Arch's CFLAGS/LDFLAGS break the ring-backed sqlx proc-macro; let cargo choose its own flags.
options=(!buildflags !lto)
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-bin" "$_pkgname-git")
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f849ea37728db6f97dcaefdee2044bf3e6f3c208d03f83db14bffc14a92f9e57')

build() {
  cd "$_pkgname-$pkgver"
  export ATOM_BUILD_VERSION="v$pkgver"
  cargo build --release --locked
}

package() {
  cd "$_pkgname-$pkgver"

  install -Dm755 target/release/atom "$pkgdir/usr/lib/atom/atom"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 .env.example "$pkgdir/usr/share/atom/.env.example"
  install -Dm644 callouts.example.yaml -t "$pkgdir/usr/share/atom/"
  cp -a config "$pkgdir/usr/share/atom/"
  cp -a email-templates "$pkgdir/usr/share/atom/"

  # The binary reads email templates from ./email-templates unless this override is set.
  install -dm755 "$pkgdir/usr/bin"
  cat >"$pkgdir/usr/bin/atom" <<'EOF'
#!/bin/sh
export ATOM_EMAIL_TEMPLATES_DIR="${ATOM_EMAIL_TEMPLATES_DIR:-/usr/share/atom/email-templates}"
exec /usr/lib/atom/atom "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/atom"
}
