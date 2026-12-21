# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
import os

class Dunereco(CMakePackage):
    """Dunereco"""

    git = "https://github.com/DUNE/dunereco"
    url = f"{git}/archive/v09_81_00d00.tar.gz"

    version("11.02.01d00", sha256="cc8a11201fa353b19f926baff5ae4e560401a057a902a04ff0e91197b378adb9")
    version("11.01.00d00", sha256="b879a38e5277eec653d3f01ab2c8d82e264442d40b99d0a358e8726f90d03bcf")
    version("11.00.00d00", sha256="71fea296c93709ad3351b3be25a2604753609382a9d9e0aa3a74e2ce13e2236a")
    version("10.32.00d01", sha256="d4e9ad4b2da727154cd297ddec550c4502ffac7327d2e0c5343e2914a0317d47")
    version("10.32.00d00", sha256="745e88599432070d59f9132854559f1ae53b7331c7644ce5db2adb6d99602610")
    version("10.31.00d00", sha256="869312046efac99f3e38f5e26280373a4dae444c7dbedf3a59210594cfc71b73")
    version("10.30.00d00", sha256="462940db605fd8eb550d953533b891ae6414c7b096603a34264e28d3ba5fd6fa")
    version("10.26.00d05", sha256="b01c665c0032e2ea3c06d714607d4e7b235ceed11949bec04bd8a29a6f899e85")
    version("10.26.00d04", sha256="f61b0d9547fbc1f5de9a3e9233357117ac969bd2501c20e68030ef17d5a4a055")
    version("10.26.00d03", sha256="81abe7b3c991d779dc53a8403c948a442393b16731c106e16deb8b73e22755ea")
    version("10.26.00d02", sha256="2d54b01f674eb953db170f73103c3ab76b0f9f234bf5518cfd37824251769c18")
    version("10.26.00d01", sha256="43e86acb402d04b61e0a5bbc8421cf526df615ec0fa186631eee6f052a3b51bd")
    version("10.25.00d00", sha256="e729261c9fb860ee3806d51d08219710ceda5cf2dec9bdc6bb2bcd3dd88908d5")
    version("10.24.00d00", sha256="74f2c5fd8a00b0f9e8c90d000d052859426a9eb671f50ffab7d3a247ecbf95fe")
    version("10.23.00d01", sha256="48270bf3d0f0896b73f63e2465cbca56c56235b3333454638ad261b78dfd7559")
    version("10.23.00d00", sha256="d7591502f9146e0a460c821917b7eb67b64f4ead040f12187560ea8cb1b58e5c")
    version("10.22.00d01", sha256="e63f93b877879423f2a88df37803a9a0a5267926ba996bd6e8926786edd596a3")
    version("10.22.00d00", sha256="49a1fd77f08bfdf89b5b8d736c91a602938f4f8ef27701ff83586aeb72a64648")
    version("10.21.02d00", sha256="c418e09689f31c73089b5983316194604eb6dd0c9b70b62c03dc0bfd072dd2fb")
    version("10.21.01d00", sha256="b1be7a9a00860bc048b13f572f075e50e1dbacc240769015db6f7fb6030588db")
    version("10.20.09d02", sha256="1933efc375cab0ea26e7b2e5f24cb90c6a92d77612b3b10c2c92edee5d005bfb")
    version("10.20.03d01", sha256="c6870fd1e852ec33bc9b790003592c8e5b8772a5732eb43d523051129c4d4ede")
    version("10.11.01d00", sha256="fb8868d47572189c071f4e0fb817eddcf3c5064eb1558bdc573147f9b76ec0d2")
    version("10.10.02d00", sha256="a7c2a656b88ec253cfbec107995825c36775ba3f449691dce228e6288aec0362")
    version("10.10.00d00", sha256="7c94cb5479fcb3503a3e8aaa9d6ad4a4c33a77f13af4d7576461648532dd124f")
    version("10.09.00d00", sha256="7fbd243b9d25f37489a5da5e2529891c6121a2fd4f6fd96039ec22800908b7de")
    version("10.08.01d00", sha256="c6af443bbd9ef67c4fc31ca1b80ccdafb62d7a256dd5ca0188a0809654dfa377")
    version("10.08.00d00", sha256="79cd268a1dbcbdb394e313ff09aa2c5febfea40a1fcd43d8acbc03a346d663bf")
    version("10.07.00d00", sha256="23167271ad932b9063f0cfa42611d9605a5c3c811ba17c9b023b72768ca8d552")
    version("10.06.00d01", sha256="4c48f715cfebb315c14f7cb6523b2d63617567b503347dd373b6a9f23c77b692")
    version("10.06.00d00", sha256="4eb8d0e8f4bab7dc5af96b15a8a6fd964b4d334fa9010d198e38f300bed16dea")
    version("10.08.02d00", sha256="1e2c283ceb0a59c6f907be327255b5fc5234a233e0a998d1b90e42fb4ec6e793")
    version("10.00.03d00", sha256="1c14a337a18b610accc24e5fb7816b029b7bde5e02f95e0684677e02847e3c5c")
    version("09.92.00d00", sha256="6bc62ced928ca36a5c9502bf7f9e6c341caeeaebf85614463a8c4fd676083248")
    version("09.91.04d01", sha256="e097a07840bc02cc30753cfbd47184d4e82318e7854765d603ba947fa16538b9")
    version("09.89.01d01", sha256="f9e352729f3c30496252de67f7f1e2b579dbcfd27076e31ee7d62a29d9260dd3")
    version("09.81.00d00", sha256="a7a64f3ed8fa5abd0f85998f065634c16c3db080123afde3faeecfb7dc2ddb46")
    version("develop", branch="develop", get_full_repo=True)

    def url_for_version(self, version):
        return f"{self.git}/archive/v{version.underscored}.tar.gz"

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    variant(
        "tensorflow",
        default=True,
        description="Include py-tensorflow",
    )

    patch("supera-10.26.00d01.patch", when="@10.26:")
    patch("supera.patch", when="@10.20:10.25")
    patch('v09_81_00d00.patch', when='@09.81.00d00')

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("hep-hpc")
    #depends_on("python")
    depends_on("py-tensorflow", when="+tensorflow")
    depends_on("grpc", when="+tensorflow")
    depends_on("py-torch")
    depends_on("triton")
    depends_on("protobuf")
    depends_on("larrecodnn")
    depends_on("larrecodnn+tensorflow", when="+tensorflow")
    depends_on("larrecodnn~tensorflow", when="~tensorflow")
    depends_on("larcv2")
    depends_on("dunecore")
    depends_on("duneprototypes")
    depends_on("hdf5@1.12:1.13")
    depends_on("highfive@:2.99")
    depends_on("larfinder")
    depends_on("nufinder")
    depends_on("wire-cell-toolkit+root")
    depends_on("cetmodules@3", type="build")
    depends_on("cmake", type="build")

    def patch(self):
        with when("+tensorflow"):
            filter_file('#include "tensorflow/cc/saved_model/tag_constants.h"',
                        '#include "tensorflow/cc/saved_model/constants.h"\n#include "tensorflow/cc/saved_model/loader.h"',
                        "dunereco/CVN/tf/tf_bundle.cc",
                        )
            filter_file("{tensorflow::kSavedModelTagServe},",
                        "{},",
                        "dunereco/CVN/tf/tf_bundle.cc",
                       )
        filter_file('find_package\( Eigen3 REQUIRED \)',
                'find_package(protobuf REQUIRED)\nfind_package( Eigen3 REQUIRED )',
                "CMakeLists.txt"
                )
        filter_file('find_ups_product\( dunepdlegacy \)',
                'find_package(dunepdlegacy REQUIRED)\nfind_package(artdaq_core REQUIRED)',
                "CMakeLists.txt"
                )
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        return args

    def setup_build_environment(self, spack_env):
        spack_env.set("TRITON_DIR", self.spec["triton"].prefix.lib)
        if os.path.exists(self.spec["py-torch"].prefix.lib64):
            spack_env.set("LIBTORCH_DIR", join_path(
                    self.spec["py-torch"].prefix.lib64,
                    "python%s/site-packages/torch"
                    % self.spec["python"].version.up_to(2),
                )
            )
        else:
            spack_env.set("LIBTORCH_DIR", join_path(
                    self.spec["py-torch"].prefix.lib,
                    "python%s/site-packages/torch"
                    % self.spec["python"].version.up_to(2),
                )
            )
        if os.path.exists(self.spec["protobuf"].prefix.lib64):
            spack_env.set("PROTOBUF_DIR", self.spec["protobuf"].prefix.lib64)
        else:
            spack_env.set("PROTOBUF_DIR", self.spec["protobuf"].prefix.lib)
        if os.path.exists(self.spec["py-tensorflow"].prefix.lib64):
            spack_env.set("TENSORFLOW_DIR",
                join_path(
                    self.spec["py-tensorflow"].prefix.lib64,
                    "python%s/site-packages/tensorflow"
                    % self.spec["python"].version.up_to(2),
                )
            )
            spack_env.set(
                "TENSORFLOW_INC",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python%s/site-packages/tensorflow/include"
                        % self.spec["python"].version.up_to(2),
                    )
                )
        else:
            spack_env.set("TENSORFLOW_DIR",
                join_path(
                    self.spec["py-tensorflow"].prefix.lib,
                    "python%s/site-packages/tensorflow"
                    % self.spec["python"].version.up_to(2),
                    )
                )
            spack_env.set(
                "TENSORFLOW_INC",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib,
                        "python%s/site-packages/tensorflow/include"
                        % self.spec["python"].version.up_to(2),
                    )
                )

    def setup_run_environment(self, run_env):
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        run_env.prepend_path("PATH", self.prefix.bin)
        run_env.prepend_path("ROOT_INCLUDE_PATH", self.prefix.include)
        run_env.append_path("FHICL_FILE_PATH", self.prefix.fcl)
        run_env.append_path("FW_SEARCH_PATH", self.prefix.gdml)
        run_env.prepend_path("WIRECELL_PATH", self.prefix.join("wire-cell-cfg"))

    def setup_dependent_run_environment(self, run_env, dspec):
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        run_env.prepend_path("PATH", self.prefix.bin)
        run_env.prepend_path("ROOT_INCLUDE_PATH", self.prefix.include)
        run_env.append_path("FHICL_FILE_PATH", self.prefix.fcl)
        run_env.append_path("FW_SEARCH_PATH", self.prefix.gdml)
        run_env.prepend_path("WIRECELL_PATH", self.prefix.join("wire-cell-cfg"))
