#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.tools import (
    DEFAULT_PATCHELF_VERSION,
    patchelf_version_path_map,
)
from extract_utils.utils import run_cmd

namespace_imports = [
    'device/motorola/msm8953-common',
    'device/motorola/aljeter',
    'vendor/motorola/msm8953-common',
    'hardware/motorola',
    'hardware/qcom-caf/msm8953',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/display',
]

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    'libgralloc1shim': lib_fixup_remove,
}


def set_soname(_ctx, _file, file_path, name, **_kwargs):
    run_cmd([
        patchelf_version_path_map[DEFAULT_PATCHELF_VERSION],
        '--set-soname',
        name,
        file_path,
    ])


blob_fixups: blob_fixups_user_type = {
    'vendor/etc/init/init.ets.rc': blob_fixup()
        .regex_replace(r'/sys/devices/soc/0\.et320', '/sys/devices/platform/soc/soc:et320'),

    'vendor/lib64/hw/gatekeeper.msm8937.so': blob_fixup()
        .call(set_soname, 'gatekeeper.msm8937.so', need_tmp_dir=False),

    'vendor/lib64/hw/keystore.msm8937.so': blob_fixup()
        .call(set_soname, 'keystore.msm8937.so', need_tmp_dir=False),

    'vendor/lib/libgralloc1.so': blob_fixup()
        .replace_needed('libgrallocutils.so', 'libgralloc1shim.so'),

    'vendor/lib/libmot_gpu_mapper.so': blob_fixup()
        .replace_needed('libgui.so', 'libgui_shim_vendor.so')
        .add_needed('libgui_vendor.so')
        .add_needed('libcamera_graphicbuffer_shim.so')
        .binary_regex_replace(rb'(_ZNK?7android13)GraphicBuffer', rb'\1SandersBuffer'),

    'vendor/lib/libmmcamera_vstab_module.so': blob_fixup()
        .replace_needed('libgui.so', 'libgui_shim_vendor.so'),

    'vendor/lib/libmmcamera_faceproc.so': blob_fixup()
        .clear_symbol_version('__aeabi_memcpy')
        .clear_symbol_version('__aeabi_memset')
        .clear_symbol_version('__gnu_Unwind_Find_exidx'),

    'vendor/lib/libmmcamera2_stats_modules.so': blob_fixup()
        .binary_regex_replace(b'\x60\xf9\x5f\x07', b'\x60\xf9\x4f\x07'),

    'vendor/lib/libmmcamera2_pproc_modules.so': blob_fixup()
        .binary_regex_replace(b'ro.product.manufacturer', b'ro.product.nopefacturer'),

    (
        'vendor/lib/libmmcamera_hdr_gb_lib.so',
        'vendor/lib/libubifocus.so',
    ): blob_fixup()
        .replace_needed('libstdc++.so', 'libstdc++_vendor.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'aljeter',
    'motorola',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(
        module, 'msm8953-common', module.vendor
    )
    utils.run()
