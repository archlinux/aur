pkgname=android-cli
pkgver=1.1.17205650
pkgrel=1
pkgdesc='Google Android CLI prebuilt binary'
arch=('x86_64')
url='https://developer.android.com/tools/agents/android-cli'
license=('LicenseRef-Android-SDK')
depends=('glibc')
options=('!strip' '!debug')

source_x86_64=(
  "android-$pkgver-x86_64::https://dl.google.com/android/cli/$pkgver/linux_x86_64/android"
  'LICENSE'
)
sha256sums_x86_64=(
  '9f1f16d70fb7b760920750161a51d2b91f82af6493b04b8c06c6cad938d7bd3d'
  '65c32078048f3fdb0ab70bd7d287d78c45a0d8e20a71b23b7ac1bf5e2e87729e'
)

check() {
  local tmp_home out
  chmod +x "$srcdir/android-$pkgver-x86_64"
  tmp_home="$(mktemp -d)"
  out="$(HOME="$tmp_home" "$srcdir/android-$pkgver-x86_64" --version 2>&1)"
  rm -rf "$tmp_home"

  grep -Fqx "$pkgver" <<<"$out"
  grep -Fq 'Downloading...' <<<"$out"
}

package() {
  install -Dm755 "$srcdir/android-$pkgver-x86_64" "$pkgdir/usr/bin/android"
  ln -s android "$pkgdir/usr/bin/android-cli"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
