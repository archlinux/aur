# Maintainer: Kanehekili (kanehekili dot media at gmail dot com)
pkgname=ytdownloader
pkgver=1.6.6
pkgrel=1
pkgdesc="GKT3 frontend for yt-dlp (the active branch of youtube-dl) with focus on best audio and video. Uses ffmpeg for joining audio & video"
url="https://github.com/kanehekili/YoutubeDownloader"
license=('GPL2' 'MIT')
depends=('python' 'python-gobject' 'ffmpeg' 'yt-dlp' 'deno')
arch=('any')
source=(https://github.com/kanehekili/YoutubeDownloader/releases/download/1.6.6/ytdownloader1.6.6.tar)
sha256sums=(a49f9589162df555ad883afccf912fd16d8464d50bd3f73092961ddce9cd21a9)

package(){	
  cd ${srcdir}
  mkdir -p "${pkgdir}/opt/${pkgname}"
  mkdir -p "${pkgdir}/usr/share/applications"
  mkdir -p "${pkgdir}/usr/bin"
  rm $srcdir/$pkgname/install.sh
  rm $srcdir/$pkgname/uninstall.sh
  # deno comes in anyway via yt-dlp -> yt-dlp-ejs -> deno, so the bundled
  # x86_64 quickjs is not needed here - dropping it keeps arch=('any')
  rm $srcdir/$pkgname/qjs
  cp $srcdir/$pkgname/YtGui.desktop $pkgdir/usr/share/applications
  cp -r $srcdir/$pkgname/* $pkgdir/opt/$pkgname
  chmod +x ${pkgdir}/opt/${pkgname}/YtGui.py
  chmod a+rx ${pkgdir}/opt/${pkgname}/yt-dlp  
  ln -sf /opt/${pkgname}/YtGui.py  ${pkgdir}/usr/bin/ytgui
}



