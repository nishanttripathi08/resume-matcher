def split_lines(text):
    lines = text.splitlines()
    new_lines = []
    for line in lines:
        new_lines.append(line.strip(" -•*\t"))
    new_lines = [line for line in new_lines if len(line.split()) > 4]
    return new_lines

