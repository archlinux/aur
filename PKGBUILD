# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname='teams-for-linux-bin'
pkgver=2.36.0
pkgrel=1
pkgdesc='Unofficial Microsoft Teams for Linux client (binary version)'
url='https://github.com/IsmaelMartinez/teams-for-linux'
license=('GPL-3.0-only')
arch=('x86_64' 'aarch64')
provides=('teams-for-linux')
conflicts=('teams-for-linux'
           'teams-for-linux-appimage'
           'teams-for-linux-git'
           'teams-for-linux-wbundled-electron'
          )
depends=('gtk3' 'libxss' 'nss' 'alsa-lib' 'nodejs')
source_x86_64=("$url/releases/download/v$pkgver/teams-for-linux_${pkgver}_amd64.deb")
source_aarch64=("$url/releases/download/v$pkgver/teams-for-linux_${pkgver}_arm64.deb")
b2sums_x86_64=('e38e00a70bdf6a6d921c1deb7159dc633fcde65cf7309920bf943833cbcb986c2971f37547b5c7e9b5586a7e1416e5b6c73be8bff2a48ce63664b69d189f1b11')
b2sums_aarch64=('aaea89eb7fb3339f2c738fed3c618fcbf4bf8ea6d3a5619b1c025fd61b5bf8ed7e590c5356d4689d5c2fb4fe53a7ba7ecb81990757890259afe392bc5e722c15')
options=('!strip')

prepare(){
 tar -xf "data.tar.xz"
}

package(){
 cp -r "opt" "$pkgdir"
 cp -r "usr" "$pkgdir"
}
