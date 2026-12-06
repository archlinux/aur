# Maintainer: Anton Karmanov <a.karmanov@inventati.org>

pkgname='stompbox-remote-bin'
pkgver='0.3.0'
pkgrel=1
pkgdesc='Guitar amplification and effects (remote UI)'
arch=('x86_64')
url="https://github.com/mikeoliphant/Stompbox"
license=('GPL-3.0-only')
groups=('pro-audio')
depends=('glibc' 'glib2' 'gtk3' 'libgcc' 'libstdc++')
optdepends=('lttng-ust2.12: CoreCLR tracing')
_comp_name="${pkgname//-bin}"
conflicts=("$_comp_name")
provides=("$_comp_name")
options=(!strip)
source=("${url}/releases/download/v${pkgver}/Stompbox-${pkgver}-linux-x64.tar.gz"
        'StompboxRemote.desktop')
b2sums=('e00ff6d0dac5d4839d0fb8cf9b8a42234e2082dc7d421b2e25a097e09b3e0c5ef53f8bba3a1bb8af54f42e07b38993fcd3d271ce81b60a4fa19877ddd461440c'
        'c3a4b848643ab8c157f74120c67200594f86eee82670f3df880eb475fb557e421a89d735c9648ab88a5449c8f3b0b8d49eb1ce08af9f97f42c3aa6d0a2b12459')

package() {
  cd "${srcdir}/Stompbox-${pkgver}-linux-x64/StompboxRemote/"

  install -d "${pkgdir}/usr/lib/StompboxRemote"
  cp -a . "${pkgdir}/usr/lib/StompboxRemote/"

  install -d -m 755 "${pkgdir}/usr/bin/"
  ln -s /usr/lib/StompboxRemote/StompboxRemote "${pkgdir}/usr/bin/StompboxRemote"

  install -D -m 644 "${srcdir}/StompboxRemote.desktop" -t "${pkgdir}/usr/share/applications/"
}
