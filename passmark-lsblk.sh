#!/bin/sh

# The app only accepts disks and partitions; report RAID, LVM and LUKS
# devices as partitions so it finds the home folder on them
/usr/bin/lsblk "$@" | sed -E 's/"type": ?"(raid[0-9]+|lvm|crypt)"/"type": "part"/'
