# Maintainer: Kanehekili (kanehekili dot media at gmail dot com)
pkgname=videoharvest
_appdir=ytdownloader
pkgver=1.7.0
pkgrel=1
pkgdesc="Best video and audio quality from YouTube, Vimeo and many other websites. GTK3 GUI for yt-dlp, joins the best audio and video with ffmpeg"
url="https://github.com/kanehekili/YoutubeDownloader"
license=('GPL2' 'MIT')
depends=('python' 'python-gobject' 'ffmpeg' 'yt-dlp' 'deno')
arch=('any')
provides=("ytdownloader=${pkgver}")
conflicts=('ytdownloader')
replaces=('ytdownloader')
source=(https://github.com/kanehekili/YoutubeDownloader/releases/download/1.7.0/videoharvest1.7.0.tar)
sha256sums=(da9e4f3ae21a77edf1b1e210ea5d64db5c1bd11f180d88c7695265b01ab57df1)

package(){
  cd ${srcdir}
  mkdir -p "${pkgdir}/opt/${_appdir}"
  mkdir -p "${pkgdir}/usr/share/applications"
  mkdir -p "${pkgdir}/usr/bin"
  rm $srcdir/$_appdir/install.sh
  rm $srcdir/$_appdir/uninstall.sh
  # deno comes in anyway via yt-dlp -> yt-dlp-ejs -> deno, so the bundled
  # x86_64 quickjs is not needed here - dropping it keeps arch=('any')
  rm $srcdir/$_appdir/qjs
  cp $srcdir/$_appdir/YtGui.desktop $pkgdir/usr/share/applications
  cp -r $srcdir/$_appdir/* $pkgdir/opt/$_appdir
  chmod +x ${pkgdir}/opt/${_appdir}/YtGui.py
  chmod a+rx ${pkgdir}/opt/${_appdir}/yt-dlp
  ln -sf /opt/${_appdir}/YtGui.py  ${pkgdir}/usr/bin/ytgui
  ln -sf /opt/${_appdir}/YtGui.py  ${pkgdir}/usr/bin/videoharvest
}



