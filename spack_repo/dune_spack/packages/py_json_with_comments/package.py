from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsonWithComments(PythonPackage):
    """JSON with Comments (jsonc) for Python. Provides the ``jsonc`` module."""

    homepage = "https://github.com/n-takumasa/json-with-comments"
    pypi = "json-with-comments/json_with_comments-1.2.10.tar.gz"

    license("MIT")

    version("1.3.0", sha256="8e9668f9aaa9f50cb546828da958c606e45f3866daceb51f16b0ee61985c0677")
    version("1.2.10", sha256="0020b321cf6c80963c85f95ce985e71332f1797ed49abfd1cd675b3bdee24a28")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.8:", type=("build", "run"), when="@1.3:")

    depends_on("py-hatchling", type="build")
    depends_on("py-hatch-vcs", type="build")

    import_modules = ["jsonc"]
