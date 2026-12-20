"""Run the pinned A test bodies with stdlib contexts on hosts lacking pytest.

No source edits. This is specific to the single pinned file, and is not a
pytest run or a replacement for repository CI.
"""
import ast
import inspect
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from audit_common import digest, manifest, need


def run(a):
    manifest(a)
    path = a.parents[2]/"tests/test_structure_atlas.py"
    need(digest(path) == "13e88b1bd47cd0c2e98aaf8c2838a794a96d9109da1e61f8e6d4fc9a7020486f"
         and __debug__ and shutil.which("gcc"), "requires pinned tests, assertions and GCC")
    tree = ast.parse(path.read_text())
    tree.body = [s for s in tree.body if not (isinstance(s, ast.Import) and s.names[0].name == "pytest")]
    # Preserve the assertions, SQL arguments and test bodies. Replace fixture
    # discovery by explicit dispatch and exception contexts by unittest's.
    params = {}
    for fn in tree.body:
        if isinstance(fn, ast.FunctionDef):
            for d in fn.decorator_list:
                if isinstance(d, ast.Call) and d.func.attr == "parametrize":
                    params[fn.name] = ast.literal_eval(d.args[1])
            fn.decorator_list = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "raises":
            node.func = ast.copy_location(ast.Name(id="expect", ctx=ast.Load()), node.func)
    case = unittest.TestCase()

    def expect(error, match=None):
        return case.assertRaises(error) if match is None else case.assertRaisesRegex(error, match)

    ns = dict(__file__=str(path), __name__="atlas_cases", expect=expect)
    exec(compile(tree, str(path), "exec"), ns)
    count = 0
    for name in sorted(k for k in ns if k.startswith("test_")):
        fn = ns[name]
        for sql in params.get(name, [None]):
            with tempfile.TemporaryDirectory() as d:
                fixture = ns["database"](Path(d))
                args = dict(tmp_path=Path(d), sql=sql)
                if "database" in inspect.signature(fn).parameters:
                    args["database"] = next(fixture)
                try:
                    fn(**{k: args[k] for k in inspect.signature(fn).parameters})
                finally:
                    if "database" in args:
                        next(fixture, None)
                    fixture.close()
            count += 1
    print("A case bodies passed", count)


if __name__ == "__main__":
    run(Path(sys.argv[1]).resolve())
