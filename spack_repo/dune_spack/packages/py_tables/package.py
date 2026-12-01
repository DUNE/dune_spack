from spack_repo.builtin.packages.py_tables.package import PyTables as BuiltinPyTables

from spack.package import *


class PyTables(BuiltinPyTables):
    """Builtin py-tables, plus a fix for importing 3.10+ without LD_LIBRARY_PATH.

    tables/__init__.py checks for libblosc2 with a bare
    ctypes.cdll.LoadLibrary("libblosc2.so") before importing its extensions.
    Spack libraries are found through RPATH, not the loader search path, so
    that check fails ("Blosc2 library not found") even though the extensions
    themselves link fine. 3.9 bundled its own copy; 3.10 does not.
    Upstream report: https://github.com/spack/spack-packages/issues/2531
    """

    def patch(self):
        if not self.spec.satisfies("@3.10:"):
            return
        blosc2 = find_libraries(
            "libblosc2", root=self.spec["c-blosc2"].prefix, shared=True, recursive=True
        )
        if not blosc2:
            raise InstallError("could not locate libblosc2 in c-blosc2 prefix")
        # Put the absolute path at the front of the search list.
        # (filter_file matches line by line.)
        filter_file(
            r"^blosc2_search_paths = \[$",
            f"blosc2_search_paths = [\n    {blosc2[0]!r},",
            join_path("tables", "__init__.py"),
        )
