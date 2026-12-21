# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *


class Dunecalib(CMakePackage):
    """Dunecalib"""

    git = "https://github.com/DUNE/dunecalib"
    url = f"{git}/archive/v09_81_00d00.tar.gz"

    version("11.02.01d00", sha256="9ac06106862f34de80441cb291192615acd6f3acd10b624123d086d0dd2320db")
    version("11.01.00d00", sha256="51773e930df78f72bfcd892cc8b0b365a827ed3d7c927468f5d673feaed2936d")
    version("11.00.00d00", sha256="2a58815a3ef79827ecb7ed5ecde20cb4da7eefce809f7e337d9728894738e8b3")
    version("10.32.00d01", sha256="b05a257c21f72f9370b9bc465ea96e8f2980dbff4200404eab70ece85c7dd9fb")
    version("10.32.00d00", sha256="322f393716df03d1c047c3d093b5f1700610d916d478d7c1be0630b1581e9a52")
    version("10.31.00d00", sha256="9f52b574804cbed07580cc60fe1fe57e4acaaf926a506d2ec781ab507e4367b2")
    version("10.30.00d00", sha256="9e0c7028044250640ada1eb9175b123ae5fef0e1459bcc82360872d282353155")
    version("10.26.00d05", sha256="1817040bb1f22d405c33297d15698ef543cd29357a39ac08b286ce6a6e3197d8")
    version("10.26.00d04", sha256="910dfc9d37dcf1629b2f2adc2cc49d6eae272b6f681350d6ebb8f760612d5302")
    version("10.26.00d03", sha256="7d507b1379b684b3dae2797eeae3f19e47cba52bf96bb934f7272523b641cb64")
    version("10.26.00d02", sha256="1f47e0b7df7ba7335959b49cee46f939dfe77b60b31d4359bf5bba88ee0f00e2")
    version("10.26.00d01", sha256="66ef506f33eb84fd2e60699b4da1969c35fe3c5647cdea51d891d387f2ec01a2")
    version("10.26.00d00", sha256="3b55af98ccb572729f46ca8503f6fec74a357c425ad4ed4b2eb85c09622b20af")
    version("10.25.00d00", sha256="f248a2ed2e990cddb2584fdba968363772fe0c4993eebc2552c0c0411293ed13")
    version("10.24.00d00", sha256="98d7ecdc697458d5695ce6aba3c11a7a1dc02908ddbb400cc4f0189c53d232f1")
    version("10.23.00d01", sha256="8f16b85a532a45eac5c7a32cd051b37633917cd48ceb73b0e83d7834d13ce19b")
    version("10.23.00d00", sha256="00556cc5818a8fa901dde0a8c4efaa233d10503ba1b247326e916f566f3e1c31")
    version("10.22.00d01", sha256="1a41d9d2635b4b68908ea91c6c11aff51ca169d313080b88fa43f75751c8bf24")
    version("10.22.00d00", sha256="64c960ba3e73b1916dac0499f3fb3aff9627e5e7e224466b6d5df740e3355a47")
    version("10.21.02d00", sha256="a9931742e3eaee56908b79f4fb139d36721dd93ce3a7894fdc08e88827bd65f1")
    version("10.21.01d00", sha256="0fb6a17a668c4ac41da22fb43afcd55c7f0a98d056b853bb727a95dc40597774")
    version("10.20.09d02", sha256="baa35d879aca25be0a85d4ffc786306e8041bde8b3b4ff9fe0b56e763a63fddb")
    version("10.20.03d01", sha256="c1a327884d7a09bdf6f3c47bc4cd3dd0e328f131163c7863a8373bb6da6ac22d")
    version("10.11.01d00", sha256="3ccab8db8c8a61fe199b19d3c5564590a3cdae6c3e06ef860d60e4328036ba96")
    version("10.10.02d00", sha256="19b8848adf351f8874727a8ba5756d8c96e32b622fcf97d546ed668a930183d6")
    version("10.10.00d00", sha256="adf709d4b54534adbd7a236e8c5c43657a06ee338425ae307a58d128ffc50b35")
    version("10.09.00d00", sha256="8a19779a089ca41de8cc6498ce37153dbeaf2af411b91026f2ae3255fbea10ad")
    version("10.08.02d00", sha256="059311324acce8eebb331923ad428397eb31e97965a18fb265de9a0d36436fc8")
    version("10.08.01d00", sha256="8ba902610b967397b6ca9281716bdba613b41b512872cd52345ea96d08c6c52d")
    version("10.08.00d00", sha256="33a2b8ab97db39172d589d1421606389d4edf88e6f2582991342059f36a9c832")
    version("10.07.00d00", sha256="4758c54f3eb3eb194bb359dd7b9ce6a7427332340da231c68ac8dbf8cf38751f")
    version("10.06.00d01", sha256="3f7b6414cb158193d93c787e820bcc5ec1bf7867f1263cf69e2303d24f142b4f")
    version("10.06.00d00", sha256="c981be97353dfcc9e8635761cefd835c556230c6c9a7035745ffa0d061958449")
    version("10.00.03d00", sha256="9e83970562ee11e07cc3da6c322c8773d73ea466e9ab5c33ab67c44172077404")
    version("09.91.04d01", sha256="419b2e89d72ce52583bd1ec16de584376daa9b3189faf6f7387a5ce44258015f")
    version("09.92.00d00", sha256="56749441ad39915e7a3cb807b57f5bc619f2a7806e374cc6f83c73610b369a06")
    version("09.81.00d00", sha256="2bdd7f71f6a0596b3bbb34b2956e6a01274773bde9697965dd887ada36f8801a")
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

    patch('v09_81_00d00.patch', when='@09.81.00d00')

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("dunecore")
    depends_on("cetmodules@3", type="build")
    depends_on("cmake", type="build")

    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
        ] 
        return args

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
