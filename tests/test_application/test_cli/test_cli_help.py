# SPDX-License-Identifier: MIT
from click.testing import CliRunner

from collectoss.application.cli.db import cli


def test_add_repos_help_excludes_developer_documentation():
    result = CliRunner().invoke(cli, ["add-repos", "--help"])

    assert result.exit_code == 0, result.output
    assert "Add repositories to CollectOSS's database from a CSV file." in result.output
    assert "repo_url,repo_group_id" in result.output
    assert "https://github.com/chaoss/collectoss.git,10" in result.output
    assert "REPO_Groups Table" in result.output
    assert "collectoss db add-github-org" in result.output
    assert "Args:" not in result.output
    assert "Raises:" not in result.output
    assert "Click context object" not in result.output
