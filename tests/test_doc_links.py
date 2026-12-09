"""Standard-library tests; also collected by the project's pytest suite."""
import importlib.util
from pathlib import Path
import shutil
import uuid
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('check_doc_links', ROOT / 'tools/check_doc_links.py')
links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(links)


class DocumentationLinks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / 'instance' / 'docs-check-tests'
        scratch.mkdir(parents=True, exist_ok=True)
        self.scratch = scratch.resolve()
        self.root = self.scratch / uuid.uuid4().hex
        self.root.mkdir()
        self.addCleanup(self.cleanup_scratch)

    def cleanup_scratch(self):
        # Only remove this test's UUID directory inside the named scratch root.
        target = self.root.resolve()
        if target.parent != self.scratch or self.root.is_symlink():
            raise RuntimeError('Refusing unexpected test cleanup target')
        shutil.rmtree(target)

    def write(self, name, text=''):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def check(self, text):
        return links.check_file(self.write('README.md', text), self.root)

    def test_valid_relative_links(self):
        self.write('guide.md')
        self.assertEqual(self.check('[Guide](guide.md)'), [])

    def test_missing_target_fails(self):
        self.assertIn('missing target', self.check('[Guide](missing.md)')[0])

    def test_fragment_and_query_are_not_part_of_filename(self):
        self.write('guide.md')
        self.assertEqual(self.check('[Guide](guide.md?view=1#setup)'), [])

    def test_escaped_and_angle_bracket_spaces(self):
        self.write('my guide.md')
        self.assertEqual(self.check('[A](my%20guide.md) [B](<my guide.md>)'), [])

    def test_external_urls_and_local_anchors_are_skipped(self):
        self.assertEqual(self.check('[Web](https://example.test/a) [Mail](mailto:x@example.test) [CDN](//example.test/a) [Here](#section)'), [])

    def test_code_and_comments_are_ignored(self):
        text = '```md\n[X](missing.md)\n```\n~~~md\n[Y](missing.md)\n~~~\n`[Z](missing.md)`\n<!-- [A](missing.md) -->'
        self.assertEqual(self.check(text), [])

    def test_parent_relative_path_inside_root(self):
        self.write('guide.md')
        path = self.write('docs/index.md', '[Guide](../guide.md)')
        self.assertEqual(links.check_file(path, self.root), [])

    def test_escape_outside_root_is_reported(self):
        self.assertIn('leaves repository', self.check('[Outside](../outside.md)')[0])

    def test_ignored_runtime_directories(self):
        self.write('README.md', '# Home')
        self.write('instance/generated.md', '[X](missing.md)')
        self.assertEqual(links.check_repository(self.root), (1, []))

    def test_cli_return_code(self):
        self.write('README.md', '[X](missing.md)')
        self.assertEqual(links.main([str(self.root)]), 1)
        self.write('missing.md')
        self.assertEqual(links.main([str(self.root)]), 0)


if __name__ == '__main__':
    unittest.main()
