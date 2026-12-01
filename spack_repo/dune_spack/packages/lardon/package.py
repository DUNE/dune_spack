import os

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class Lardon(PythonPackage):
    """LARDON: Liquid Argon Reconstruction Done in pythON.

    Charge and light reconstruction for DUNE prototypes (ProtoDUNE-HD/VD,
    coldboxes, 50L). Dependencies mirror the ``prod`` environment of the
    upstream pixi.toml.
    """

    homepage = "https://github.com/dune-lardon/lardon"
    git = "https://github.com/dune-lardon/lardon.git"

    # Upstream has no release tags; pin commits and name them
    # <pyproject version>.<commit date>.
    version("main", branch="main")
    version("1.0.0.20260904", commit="3089ca97058696d60025cde4ab36fc1fbc430ac4")

    # pyproject.toml says ">=3.11, <3.12", but upstream's pixi.lock runs it on
    # 3.13 (pixi does not enforce requires-python for editable path deps).
    # The upper bound is dropped in patch() below.
    depends_on("python@3.11:", type=("build", "run"))

    # ">=61" from pyproject; 62.3 is needed for "**" globs in package-data.
    depends_on("py-setuptools@62.3:", type="build")

    # [dependencies] from pixi.toml (conda-forge -> spack names)
    depends_on("py-matplotlib@3.10.8:3", type=("build", "run"))
    depends_on("py-numpy@2.3.5:2", type=("build", "run"))
    depends_on("py-numba@0.62.1:0.62", type=("build", "run"))
    depends_on("py-scikit-learn@1.7.2:1", type=("build", "run"))
    depends_on("py-scipy@1.16.3:1", type=("build", "run"))
    depends_on("py-numexpr@2.14.1:2", type=("build", "run"))
    depends_on("py-tables@3.10.2:3", type=("build", "run"))
    depends_on("py-h5py@3.15.1:3", type=("build", "run"))
    depends_on("py-colorcet@3.1.0:3", type=("build", "run"))
    depends_on("py-bottleneck@1.6.0:1", type=("build", "run"))
    depends_on("py-psutil@7.1.3:7", type=("build", "run"))
    depends_on("py-rtree@1.4.1:1", type=("build", "run"))
    # [pypi-dependencies] from pixi.toml
    depends_on("py-json-with-comments@1.2.10:1", type=("build", "run"))

    import_modules = ["lardon"]

    def patch(self):
        filter_file(
            r'requires-python\s*=\s*">=3.11,\s*<3.12"',
            'requires-python = ">=3.11"',
            "pyproject.toml",
        )
        # lardon reads settings/**/*.json|txt at runtime via $LARDON_PATH,
        # but pyproject.toml does not declare them as package data, so a
        # non-editable install would drop them.
        with open("pyproject.toml", "a") as f:
            f.write(
                "\n[tool.setuptools.package-data]\n"
                'lardon = ["settings/**/*", "lardenv.yml"]\n'
            )

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # config.py: settings are read from $LARDON_PATH/settings/...
        # LARDON_RECO / LARDON_PLOT default to the cwd and are left to the user.
        env.set(
            "LARDON_PATH",
            join_path(self.prefix, self.spec["python"].package.purelib, "lardon"),
        )

    @run_after("install")
    @on_package_attributes(run_tests=True)
    def check_settings_installed(self):
        settings = join_path(
            self.prefix, self.spec["python"].package.purelib, "lardon", "settings"
        )
        for f in ("default_reco_parameters.json", "pdhd/geo.json", "pdvd/geo.json"):
            if not os.path.isfile(join_path(settings, f)):
                raise InstallError(f"lardon settings file missing from install: {f}")

    def test_help(self):
        """run lardon -h"""
        lardon = which(self.prefix.bin.lardon)
        out = lardon("-h", output=str.split, error=str.split)
        assert "-det" in out
