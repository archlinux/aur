#!/usr/bin/env ruby
# vim: set noet sta sw=4 ts=4 :

require "json"
require "open-uri"
require "time"
require "uri"

REPO = "baconpaul/airwin2rack"
BASE = "https://github.com/#{REPO}/releases/tag/DAWPlugin"
API  = "https://api.github.com/repos/#{REPO}/commits/"
VERS = '.lastseen'

commit = nil
date   = nil

URI.open( BASE ) do |u|
    commit = u.read.match( %r|/commit/([0-9a-f]{40})| )[1]
end

URI.open( API + commit ) do |u|
    date = JSON.parse( u.read ).dig( "commit", "committer", "date" )
    date = Time.parse( date )
end

vers = "%s-%s" % [ date.strftime("%Y-%m-%d"), commit[0, 7] ]
last = File.read( VERS ).chomp rescue nil

exit 0 if vers == last

File.open( VERS, 'w' ) {|f| f.print vers }
File.open( 'PKGBUILD', 'w' ) do |f|
    f.puts DATA.read.sub( '__VERSION__', vers.gsub('-', '.') )
end

puts "New version found!  #{vers}"
system 'make'
system "jj desc -m \"Update to #{vers}.\""
system 'jj new'


__END__
# Maintainer: Mahlon E. Smith <mahlon@martini.nu>
# vim:set ts=2 sw=2 et:

pkgname=airwindows-consolidated-bin
pkgver=__VERSION__
_airwin=$(echo ${pkgver} | sed -e 's/\./\-/g')
pkgrel=1
pkgdesc="The entirety of the Airwindows collection as LV2, VST3, and CLAP."
arch=('x86_64')
url="https://www.airwindows.com/consolidated/"
license=('GPL3')
groups=(clap-plugins lv2-plugins pro-audio vst3-plugins)
options=('!debug')
conflicts=(airwindows-consolidated-git)
source=("AirwindowsConsolidated-${_airwin}-Linux.zip::https://github.com/baconpaul/airwin2rack/releases/download/DAWPlugin/AirwindowsConsolidated-${_airwin}-Linux.zip")
sha256sums=('UPDATE')

_install_plugin() {
  local type="$1"
  mkdir -p "$pkgdir/usr/lib/${type}"
  cp -r "$srcdir/awcons-products/Airwindows Consolidated.${type}" "$pkgdir/usr/lib/${type}/"
}

package() {
  _install_plugin "clap"
  _install_plugin "lv2"
  _install_plugin "vst3"
}

