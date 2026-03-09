def fmt(t):

    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int((t % 1) * 1000)

    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def export_srt(data, outfile):

    with open(outfile, "w", encoding="utf8") as f:

        for i, line in enumerate(data):

            start = line["time"]

            if i + 1 < len(data):
                end = data[i+1]["time"]
            else:
                end = start + 3

            f.write(f"{i+1}\n")
            f.write(f"{fmt(start)} --> {fmt(end)}\n")
            f.write(f"{line['text']}\n\n")