import os
import stat

EXCUSE = "Running late \u2014 my cables are filibustering about overtime and refuse to yield the floor."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
