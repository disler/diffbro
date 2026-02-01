import subprocess


def main():
    # Build the package
    subprocess.run(["uv", "build"], check=True)
    # Publish to PyPI
    subprocess.run(["uv", "publish"], check=True)


if __name__ == "__main__":
    main()
