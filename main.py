import os

LINE = "ITS MOM!! I hit Share Location by mistake. It says Taco Bell, not the gym. Bring your mother a Crunchwrap Supreme."


def main():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    targets = tuple(
        directory
        for directory in (env_dir, "/output", os.path.join(".", "output"))
        if directory
    )

    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    main()
