# shellcheck shell=bash
# -*- mode: sh -*-

# Maintainer: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>

_pkgname='fuc'
pkgname="$_pkgname-bin"
pkgdesc='Fast Unix Commands: Performance focused alternatives to cp(1) and rm(1) (pre-compiled)'
pkgver=3.3.0
pkgrel=1
url='https://github.com/SUPERCILEX/fuc'
changelog="$_pkgname.changelog"
arch=('aarch64' 'x86_64')
license=('Apache-2.0')
depends=('glibc')
provides=('cpz' 'fuc' 'rmz')
conflicts=("${provides[@]}")
_readme="README-$pkgver.md::https://raw.githubusercontent.com/SUPERCILEX/fuc/master/README.md"
noextract=({cpz,rmz}-"$CARCH-$pkgver")
source_aarch64=(
  "cpz-aarch64-$pkgver::$url/releases/download/$pkgver/aarch64-unknown-linux-gnu-cpz"
  "rmz-aarch64-$pkgver::$url/releases/download/$pkgver/aarch64-unknown-linux-gnu-rmz"
  "$_readme"
)
source_x86_64=(
  "cpz-x86_64-$pkgver::$url/releases/download/$pkgver/x86_64-unknown-linux-gnu-cpz"
  "rmz-x86_64-$pkgver::$url/releases/download/$pkgver/x86_64-unknown-linux-gnu-rmz"
  "$_readme"
)

package() {
  for _exe in cpz rmz; do
    install -Dm0755 "$_exe-$CARCH-$pkgver" "$pkgdir/usr/bin/$_exe"
  done

  install -Dm0644 "README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

  cd "$pkgdir/usr/share/doc/" && ln -srf "$pkgname" "$_pkgname"
}

sha256sums_aarch64=(
  '9fdf05a1d1983f64906f2cdd430a26d979fdcd67772c2604ca248a642456a923'
  '70425301eafc02aca3fcdfe51ca50d5b64df5aa28393186993d738e972b21f1f'
  'SKIP'
)
sha256sums_x86_64=(
  'b394313893d0f26450ca5babb0642f67418d20c273bf47668adbfbd2d64fe0be'
  '2ea77fdbf1b13cef795413e400634d8f47bc45cd8d1a2377516c3697544599c1'
  'SKIP'
)

# eof
