# Co-Maintainer:  tilal6991 <lalitmaganti@gmail.com>
# Co-Maintainer:  vanpra <pranavmaganti@gmail.com>
# Contributor: danyf90 <daniele.formichelli@gmail.com>
# Contributor: Philipp 'TamCore' B. <philipp [at] tamcore [dot] eu>
# Contributor: Jakub Schmidtke <sjakub-at-gmail-dot-com>
# Contributor: Christoph Brill <egore911-at-gmail-dot-com>
# Contributor: Lubomir 'Kuci' Kucera <kuci24-at-gmail-dot-com>
# Contributor: Tad Fisher <tadfisher at gmail dot com>
# Contributor: Marijan Smetko <msmetko@msmetko.xyz>

pkgname=android-studio-canary
pkgver=2026.3.2.3
pkgrel=1
pkgdesc="The Official Android IDE (Canary branch)"
arch=('x86_64')
url="https://developer.android.com/studio/preview"
license=('Apache-2.0')
makedepends=('unzip' 'zip')
depends=('alsa-lib' 'fontconfig' 'freetype2' 'libxrender' 'libxtst' 'which')
optdepends=('gtk2: GTK+ look and feel'
            'libbsd: emulator support'
            'libgl: emulator support'
            'libxkbcommon: Wayland support for the bundled runtime'
            'libxkbfile: emulator support'
            'ncurses5-compat-libs: native debugger support'
            'vulkan-icd-loader: Vulkan acceleration for Gemini local models')
options=('!strip')
source=("https://edgedl.me.gvt1.com/android/studio/ide-zips/2026.3.2.3/android-studio-stingray2-canary3-linux.tar.gz"
        "$pkgname.desktop")
sha256sums=('56f058dc3fa81643400351c701a467099981c89e26418cfa980d73ae9710c033'
            '12ff377490cff386ba7b3ab9c94adfc2ca99515fdfad4773813268217dcd56b7')

package() {
  cd "$srcdir/android-studio"

  # Change the product name to produce a unique WM_CLASS attribute.
  mkdir -p idea
  unzip -p lib/resources.jar idea/AndroidStudioApplicationInfo.xml \
      | sed "s/\"Studio\"/\"Studio Canary\"/" >idea/AndroidStudioApplicationInfo.xml
  zip -r lib/resources.jar idea
  rm -r idea

  # Install the application.
  install -d "$pkgdir/opt/$pkgname" "$pkgdir/usr/bin"
  cp -a bin lib jbr license plugins product-info.json build.txt LICENSE.txt NOTICE.txt "$pkgdir/opt/$pkgname"
  ln -s "/opt/$pkgname/bin/studio" "$pkgdir/usr/bin/$pkgname"

  # Copy license.
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"

  # Add the icon and desktop file.
  install -Dm644 bin/studio.png "$pkgdir/usr/share/pixmaps/$pkgname.png"
  install -Dm644 "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"

  chmod -R ugo+rX "$pkgdir/opt"
}
