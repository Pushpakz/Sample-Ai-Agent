def save_to_md(content, name):
    filename = f"output/{name}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {name} Info\n\n")
        f.write(content)

    return filename