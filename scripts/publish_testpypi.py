import subprocess


def main():
    # Build the package
    subprocess.run(["uv", "build"], check=True)
    # Publish to TestPyPI
    subprocess.run(
        ["uv", "publish", "--publish-url", "https://test.pypi.org/legacy/"],
        check=True,
    )


if __name__ == "__main__":
    main()
