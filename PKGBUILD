# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
# Contributor: rvid <contact at rvid dot eu>
# Contributor: OpenSorcerer <alex at opensourcery dot eu>
pkgname=airvpn-suite-bin
_pkgname=AirVPN-Suite
pkgver=2.2.0
pkgrel=1
pkgdesc="AirVPN free and open source suite based on WireGuard and AirVPN OpenVPN 3 library fork"
arch=('x86_64' 'armv7l' 'aarch64')
url="https://airvpn.org/linux/suite"
license=('GPL-3.0-or-later')
depends=(
  'bash'
  'dbus'
  'libgcc'
  'libstdc++'
  'openssl-3'
)
provides=(
  "${pkgname%-bin}"
  'bluetit'
  'cuckoo'
  'goldcrest'
  'hummingbird'
)
conflicts=(
  "${pkgname%-bin}"
  'bluetit'
  'cuckoo'
  'goldcrest'
  'hummingbird'
)
backup=('etc/airvpn/bluetit.rc')
install="${pkgname%-bin}.install"
source_x86_64=("https://eddie.website/repository/AirVPN-Suite/$pkgver/AirVPN-Suite-x86_64-$pkgver.tar.gz"{,.sha512})
source_armv7l=("https://eddie.website/repository/AirVPN-Suite/$pkgver/AirVPN-Suite-armv7l-$pkgver.tar.gz"{,.sha512})
source_aarch64=("https://eddie.website/repository/AirVPN-Suite/$pkgver/AirVPN-Suite-aarch64-$pkgver.tar.gz"{,.sha512})
sha512sums_x86_64=('41aef64ed24185862d3e34d09242e9eb396785b20e4468efa72abd0e3d471cb09a642c698317aa401c4bd1ce6d210bb3362bccc88927ea94ed60cdbcf89c89a9'
                   'c7aef2fa9d5fe7ffb7f727c0c226e6579a45343e6f27bf7deacafa63a396e48aeb61d29ec575fa1f162da72778636ce54170ead7d820910c9142feb510134fe6')
sha512sums_armv7l=('3472868801dbde644222b7eabfb4d6fa2a37ed3d8e873761d482979032536b75578b98c9df7df47cb5e67514ff8f3a8cf560fd9ac6a9aac94b6f0437c1394fe5'
                   '5e658d6be01760cd28cb7e2cfac2c696f62a1ee76eef84b7c98e52e8728eaa29fa81242867dbfc590cd0bc040a4c5142367103ec8262b775d579523607ce3285')
sha512sums_aarch64=('723d8095aa998b83ca72ed3110285120967727946356c8cf8fa750ae70b91be9fa191641486f4f62bd59635e9c1aac68d3965146f80ea2cf58967c150ce2435b'
                    '8800b5c4e0299cb64c133915e53c0369ed6fa581cf9950a3bdd9a724af8b8eaaa0b587ffc95a69d720a56b5af6eb28639d69693b5c20027589c4ce6a026626f6')

prepare() {
  sha512sum --check "AirVPN-Suite-${CARCH}-$pkgver.tar.gz.sha512"

  cd AirVPN-Suite
  rm -v bin/.gitkeep

  sed -i 's|sbin|usr/bin|g' etc/systemd/system/bluetit.service README.md
}

package() {
  cd AirVPN-Suite
  install -Dm755 bin/* -t "$pkgdir/usr/bin/"
  install -Dm600 etc/airvpn/* -t "$pkgdir/etc/airvpn/"
  install -Dm644 etc/bash-completion/* -t "$pkgdir/usr/share/bash-completion/completions/"
  install -Dm644 etc/dbus-1/system.d/* -t "$pkgdir/usr/share/dbus-1/system.d/"
  install -Dm644 etc/site-functions/* -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 etc/systemd/system/*.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 README-hummingbird.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
