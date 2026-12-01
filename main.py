# Entry program for a make.fun one-line contest.
LINE = "They warned AI would take our jobs, but my laptop still asks my permission three times to install an update."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
