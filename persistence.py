"""Patterns of clearing in Tshopo."""

def analyze(data):
    years, cut = data["years"], data["threshold_pct"]
    if len(years)<2 or any(b!=a+1 for a,b in zip(years,years[1:])) or not 0<cut<=100:
        raise ValueError("Use consecutive years and a valid cutoff")
    rows = []
    for area,values in data["annual_pct"].items():
        if len(values)!=len(years) or any(not 0<=x<=100 for x in values if x is not None):
            raise ValueError("Check annual percentages")
        flags = [None if x is None else x>=cut for x in values]
        run = 0
        for f in flags:
            run = run+1 if f else 0
        if flags[-1] is None or (run==1 and flags[-2] is None):
            status = "uncertain"
        elif run>=2:
            status = "persistent"
        elif run:
            status = "recent"
        else:
            status = "below threshold"
        rows.append(dict(area=area,status=status,current_run=run,high_years=flags.count(True),
                         observed=len(years)-flags.count(None),last_pct=values[-1]))
    return sorted(rows, key=lambda r:(-r["current_run"],-r["high_years"],r["area"]))

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
