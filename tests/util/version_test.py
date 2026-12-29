import pytest

from tatsu.util import Version


@pytest.mark.parametrize(
    'version', ['5.24.1b1', '5.24.1-b.1', '5.24.1.b-1', '5.24.1_b_1']
)
def test_parse_prerelease_separators(version):
    parsed = Version.parse(version)
    assert (parsed.level, parsed.serial) == ('b', 1)
