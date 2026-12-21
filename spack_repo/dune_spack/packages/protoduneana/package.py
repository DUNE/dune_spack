# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
import os

class Protoduneana(CMakePackage):
    """Protoduneana"""

    git = "https://github.com/DUNE/protoduneana"
    url = f"{git}/archive/v09_81_00d00.tar.gz"

    version("11.02.01d00", sha256="cfb8eb7cd4d5db66a656c7da483e1bd72ccbfbd64fc42cdb5767e3693e514da1")
    version("11.01.00d00", sha256="91ed3820e3e69a34a8ea525d964a61218bdc600b85275bbc1da0190049ea977a")
    version("11.00.00d00", sha256="91356ab0ae4860120a806cedd514a174c500908045a97eb63554e9ad121154bc")
    version("10.32.00d01", sha256="2f03e26705a7e21e22aa17921e75daead555ab2b26fa1ae86f6dc1dda7a6ef1d")
    version("10.32.00d00", sha256="c0661746a4d7dde68564b6ee8cedfe2d12f9cb58a60de1bf693ea9c2f7c9b781")
    version("10.31.00d00", sha256="1d452bbd877a87a39d92ed0e359cd6f3691b1258aabfd18adaf0f6c85c90ee32")
    version("10.30.00d00", sha256="04a70a0ab7296198817a4fd1f4f9ea22d733da80310ddedf4e41fdb63534f772")
    version("10.26.00d05", sha256="af9ba341a147543d8182c860ecf47ef8ccb58781980369cab5f329c7f14f3f6c")
    version("10.26.00d04", sha256="90b62444e55e7eb7778e71d0f610a634653553aee1ef8ec2977c5a4d35480ca7")
    version("10.26.00d03", sha256="d9320421c5d6b512bc5408a3d1d759be1ed49ac84af8deee3212effd4a9cf825")
    version("10.26.00d02", sha256="39d8072ed0e2b4b436d2c8c16d69636ebb4f298da0b0daeffc31588d6d984208")
    version("10.26.00d01", sha256="d47405a606a5af09543a8e17f4b079fa64654fb333ef35c121a045a8a16f17cd")
    version("10.26.00d00", sha256="5baf2698a41797aa2fe8b8f7ae3d3515c6903a0099521c47c2f296c90dda97b3")
    version("10.25.00d00", sha256="d66ec642c6b33ad577b419285c99230eb46b805ce729f3696d2d2895130100ef")
    version("10.24.00d00", sha256="c60bd5e076985512da77ca6b631b75de3a1d26e52901491f5c6a0464e5ab5eff")
    version("10.23.00d01", sha256="67d98c04a9144780d7c445a7f25d121933f089b2d08b9b1eac4f7412254d0d7f")
    version("10.23.00d00", sha256="0058f7b23d57558f1a807d728c5591a43e3cbe00d92b6559a7ec59cda1a595a9")
    version("10.22.00d01", sha256="35febbbc8658d462cb51189427929509d3a10624b2eb9566853ec07a23cf5116")
    version("10.22.00d00", sha256="d770010ecd1774d5eda887968dca1ea7fbffb5e50bf6e430ae7778ffa4aebfb2")
    version("10.21.02d00", sha256="c589a48f86ec49fd521ee760bfa486cc55749d139768da885fc1275c0e168194")
    version("10.21.01d00", sha256="020e898811ca1410039d7e5040158b642cc74dda2637b0af4a2b0dbc41d159c2")
    version("10.20.09d02", sha256="7d2d4ed6621f56875b4faf3181c9a36f64a75c5aa19377e09ae1de26783b7c6a")
    version("10.20.03d01", sha256="8ae2352219d3064001259ab7a7afe6962cebd7d6b3c0718440e1e085e5f8e3e3")
    version("10.11.01d00", sha256="50aa0975e356ecc4ac60db904557faa0ebe212420b5df13fec6c7e9acc35940d")
    version("10.10.02d00", sha256="ab13f95e06ae6ed29b1f1a1424cb703f8cae53d0145b5a9f2e23af9b9208f071")
    version("10.10.00d00", sha256="e5d9c3bc53fa5240b744db3074d854ebdf9fbc72c6d2b4f891867d5aaa382de4")
    version("10.09.00d00", sha256="c17d4727e6f15ca09ffd05cba23e0f3cdc482b90c46c41e01803b005c078fd98")
    version("10.08.02d00", sha256="d06274906c50c37bf9fa4f38ecdfa5ce40e44b2df5f925112b78c0a5c8d836e3")
    version("10.08.01d00", sha256="caa2e54f238843fdd04025793661cea95e9cd926c401a6624a89e071fa3d25f6")
    version("10.08.00d00", sha256="c605e43e51fc7bdf16751eae2ab196e3368def90e825357c5862949f189c0a14")
    version("10.07.00d00", sha256="f944561cfda2697385b984fbd27d62397497439643987ea2ebf5c795c9ac5c28")
    version("10.06.00d01", sha256="182a018aa8780801991297158d329ee9f59a211eeae1840f3531f73cdb71d5ca")
    version("10.06.00d00", sha256="6d9306c2b2279e724d3a6e5e4759e0a204c1d1351430d951ee4bf51b89231881")
    version("10.00.03d00", sha256="e94a603f2469e9c46d140882c6b44d902eb2d8f7d81db0f1ffcaf50d052263da")
    version("09.92.00d00", sha256="27d7a23868279c61c4f63407e89fadec342eb19c4a8d55882cf8dc875d858055")
    version("09.91.04d01", sha256="1a2d908938a0f15cde2859aff2400f99760faa06f83228730d8dda910a8c6b12")
    version("09.89.01d01", sha256="50df6c272d564a6c8d158f229d500a25fff9fa262821a47876083bd3059df213")
    version("09.81.00d00", sha256="f490a31fe519217539ecd2e46194f70d179fa70a023a163d84e89d9e07f41695")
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

    patch("https://github.com/DUNE/protoduneana/commit/87d57aee0ff099783aa560b35e769256cac5d652.patch?full_index=1",
          sha256="408f340af534805c67e693480f677c8e934024244fcf1c661bd534daebd6a605", when="@10.20.03d01")
    patch('v09_81_00d00.patch', when='@09.81.00d00')
    patch('artdaq-core-v4.0.patch', when='^artdaq-core@v4:')

    def patch(self):
        filter_file("find_package\( nufinder REQUIRED \)",
                    "find_package(protobuf REQUIRED)\nfind_package(nufinder REQUIRED)",
                    "CMakeLists.txt"
                    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("artdaq-core")
    depends_on("larrecodnn")
    depends_on("larrecodnn~tensorflow", when="~tensorflow")
    depends_on("larrecodnn+tensorflow", when="+tensorflow")
    depends_on("torch-scatter")
    depends_on("grpc")
    depends_on("hep-hpc")
    depends_on("duneopdet")
    depends_on("duneprototypes")
    depends_on("dunereco")
    depends_on("dunesim")
    depends_on("python")
    depends_on("py-tensorflow", when="+tensorflow")
    depends_on("geant4reweight")
    depends_on("nusystematics")
    depends_on("systematicstools")
    depends_on("larfinder", type="build")
    depends_on("nufinder", type="build")
    depends_on("cetmodules@3", type="build")
    depends_on("cmake", type="build")

    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        with when("+tensorflow"):
            tdir = "{0}/lib/python{1}/site-packages/tensorflow".format(
                    self.spec["py-tensorflow"].prefix, self.spec["python"].version.up_to(2)
                    )
            if not os.path.exists(tdir):
                tdir = "{0}/lib64/python{1}/site-packages/tensorflow".format(
                    self.spec["py-tensorflow"].prefix, self.spec["python"].version.up_to(2)
                    )
            args.append("-DTensorFlow_ROOT:FILEPATH={0}".format(tdir))
            args.append("-DTensorFlow_cc_LIBRARY:FILEPATH={0}/libtensorflow_cc.so.2".format(tdir))
            args.append("-DTensorFlow_framework_LIBRARY:FILEPATH={0}/libtensorflow_framework.so.2".format(tdir))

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
        spack_env.set("PROTOBUF_DIR", self.spec["protobuf"].prefix.lib)
        with when("+tensorflow"):
            if os.path.exists(self.spec["py-tensorflow"].prefix.lib64):
                spack_env.set( "TENSORFLOW_INC",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python%s/site-packages/tensorflow/include"
                        % self.spec["python"].version.up_to(2),
                    )
                )
                spack_env.set("TENSORFLOW_DIR",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python%s/site-packages/tensorflow"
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
                spack_env.set( "TENSORFLOW_INC",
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
        run_env.append_path("FHICL_FILE_PATH", "{0}/fcl".format(self.prefix))
        run_env.append_path("FW_SEARCH_PATH", "{0}/gdml".format(self.prefix))

    def setup_dependent_run_environment(self, run_env, dspec):
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        run_env.prepend_path("PATH", self.prefix.bin)
        run_env.prepend_path("ROOT_INCLUDE_PATH", self.prefix.include)
        run_env.append_path("FHICL_FILE_PATH", "{0}/fcl".format(self.prefix))
        run_env.append_path("FW_SEARCH_PATH", "{0}/gdml".format(self.prefix))
