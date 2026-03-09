def format_time(t):

    m = int(t // 60)
    s = t % 60

    return f"{m:02}:{s:05.2f}"


def export_lrc(data, outfile):

    with open(outfile, "w", encoding="utf8") as f:

        for entry in data:

            ts = format_time(entry["time"])

            f.write(f"[{ts}] {entry['text']}\n")