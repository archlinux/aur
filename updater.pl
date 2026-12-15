#! /usr/bin/perl -w

################################################################################
# Replacement updater script for AUR package
################################################################################
use strict;
use Getopt::Long;
use File::Temp qw(tempdir);

my $installer = "";
GetOptions("installer=s" => \$installer);

sub fail {
	print "\nUpdate failed: $_[0]\nHit <ENTER> to close this window.\n";
	my $input = <STDIN>;
	exit 1;
}

# private directory: a fixed path in /tmp could be pre-created by another local user
my $workDir = tempdir("pixum-update-XXXXXX", TMPDIR => 1);
chdir($workDir) or fail("cannot enter $workDir");
system("wget", "https://aur.archlinux.org/cgit/aur.git/snapshot/pixum-fotowelt.tar.gz", "-O", "pixum-fotowelt.tar.gz") == 0
	or fail("cannot download the AUR snapshot");
system("tar", "-xf", "pixum-fotowelt.tar.gz") == 0 or fail("cannot unpack the AUR snapshot");

rename("pixum-fotowelt", "pixum-software") or fail("unexpected snapshot layout");
chdir("pixum-software") or fail("cannot enter build directory");

system("mv", $installer, "./") == 0 or fail("cannot move installer '$installer'");
$installer =~ s!.*/!!;
$ENV{_UPDATING} = 1;
$ENV{_SETUP_FILE} = $installer;
$ENV{_RENAME} = 'APPLICATION NAME';
system("makepkg", "--install", "--noconfirm", "--clean") == 0 or fail("makepkg failed");

print "\nHit <ENTER> to close this window.\n";
my $input = <STDIN>;
