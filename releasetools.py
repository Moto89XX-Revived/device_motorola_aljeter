#
# Copyright (C) 2026 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

PARTITIONS = (
    ("/dev/block/bootdevice/by-name/padA", "/cache"),
    ("/dev/block/bootdevice/by-name/kpan", "/metadata"),
)

def FullOTA_InstallEnd(info):
  OTA_InstallEnd(info)

def IncrementalOTA_InstallEnd(info):
  OTA_InstallEnd(info)

def OTA_InstallEnd(info):
  info.script.Print("Wiping the cache and metadata partitions...")
  for device, mount_point in PARTITIONS:
    info.script.AppendExtra(
        'ifelse(is_mounted("{1}"), unmount("{1}"));\n'
        'format("ext4", "EMMC", "{0}", "0", "{1}") || '
        'ui_print("Failed to format {1}");'.format(device, mount_point))
