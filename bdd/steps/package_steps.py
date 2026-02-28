from pathlib import Path
import zipfile

from behave import given, then


def _zip_members(zip_path: Path):
    with zipfile.ZipFile(zip_path) as archive:
        return archive.namelist()


@given("the repository root contains package zip files")
def step_collect_packages(context):
    context.package_zips = sorted(Path.cwd().glob("*.zip"))


@then("at least 1 package zip exists")
def step_at_least_one_package(context):
    assert context.package_zips, "Expected at least one package zip at repo root"


@then("each package zip contains a main module matching the package name")
def step_each_has_main_module(context):
    for zip_path in context.package_zips:
        expected = f"{zip_path.stem}.py"
        members = _zip_members(zip_path)
        assert expected in members, (
            f"{zip_path.name} missing main module {expected}"
        )


@then("each package zip contains at least one Python source file")
def step_each_has_python(context):
    for zip_path in context.package_zips:
        members = _zip_members(zip_path)
        has_python = any(member.endswith(".py") for member in members)
        assert has_python, f"{zip_path.name} has no Python sources"
