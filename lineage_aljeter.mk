#
# Copyright (C) 2026 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit_only.mk)
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Device
$(call inherit-product, $(LOCAL_PATH)/device.mk)

TARGET_BOOT_ANIMATION_RES := 720

PRODUCT_BRAND := motorola
PRODUCT_DEVICE := aljeter
PRODUCT_MANUFACTURER := motorola
PRODUCT_MODEL := Moto G6 Play
PRODUCT_NAME := lineage_aljeter

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildFingerprint="motorola/aljeter/aljeter:9/PPPS29.55-35-18-7/6a0d0:user/release-keys" \
    BuildDesc="aljeter-user 9 PPPS29.55-35-18-7 6a0d0 release-keys" \
    DeviceName=aljeter
