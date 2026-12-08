# shellcheck shell=bash
# -*- sh -*-

#  Maintainer: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>
# Contributor: Filipe Nascimento <flipee at tuta dot io>

pkgname=dstask
pkgdesc='Git-powered terminal-based todo/note manager with full markdown note for each task'
pkgver=1.1.0
pkgrel=1
url='https://github.com/naggie/dstask'
arch=('aarch64' 'armv6h' 'armv7h' 'i686' 'x86_64' )
license=('MIT')
makedepends=('git' 'go')
depends=('glibc')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('71ae06f8f2e02ccbccd69f59f84c4036242e3d26ab14d001d68ce7f6a33881ba')

build() {
  _commit=$(zcat "$pkgname-$pkgver.tar.gz" | git get-tar-commit-id)

  cd "$pkgname-$pkgver"

  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"

  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  _GOLDFLAGS="-linkmode=external \
    -X \"github.com/naggie/dstask.GIT_COMMIT=$_commit\"
    -X \"github.com/naggie/dstask.VERSION=$pkgver\"
    -X \"github.com/naggie/dstask.BUILD_DATE=$(date -ud@"$SOURCE_DATE_EPOCH" +%FT%TZ)\""

  go mod tidy

  for _exe in dstask{,-import}; do
    go build -ldflags="$_GOLDFLAGS" -o "$_exe" "./cmd/$_exe/main.go"
  done

  for _shell in bash fish nushell zsh; do
    ./dstask "$_shell-completion" > "_completions.$_shell"
  done

  cat <<EOF >_completions.nu
module completions {

$(cat _completions.nushell)

}

export use completions *
EOF
}

check() {
  cd "$pkgname-$pkgver"

  ./dstask version
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm0755 -t "$pkgdir/usr/bin" dstask{,-import}
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname" ./*.md doc/*.md
  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE

  install -Dm0644 _completions.bash "$pkgdir/usr/share/bash-completion/completions/$pkgname"
  install -Dm0644 _completions.fish "$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"
  install -Dm0644 _completions.nu   "$pkgdir/usr/share/nushell/vendor/autoload/$pkgname.nu"
  install -Dm0644 _completions.zsh  "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
}

# eof
