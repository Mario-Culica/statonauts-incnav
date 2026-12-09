"""Release calendar of IGI's PT/CA files on data.gov.ro, rebuilt from the portal catalogue (ckan_igi_2026-12-09.json).

The period of each file is read from the dataset title ("PERIOADA 06.02-12.02.2023", "LUNA AUGUST 2024") or, for the
2022 files whose titles do not give it, from the file name ("Saptamana 03.10 -09.10.2022.xlsx"). The upload date is the
resource's "created" date. Duplicated uploads of the same period keep the first one.
"""
import json, os, re
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
LUNI = {m: i + 1 for i, m in enumerate("ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie".split())}
RX = re.compile(r"(\d{1,2})(?:\.(\d{1,2}))?(?:\.(\d{4}))?\s*-\s*(\d{1,2})[.\-](\d{1,2})[.\-](\d{4})")


def period(text):
    t = text.lower().replace("–", "-")
    m = re.search(r"luna\s*_?\s*([a-zăîâșşțţ]+)\s+(\d{4})", t)
    if m and m.group(1) in LUNI:
        s = pd.Timestamp(int(m.group(2)), LUNI[m.group(1)], 1)
        return s, s + pd.offsets.MonthEnd(0), "monthly"
    m = RX.search(t)
    if not m:
        return None
    d1, m1, y1, d2, m2, y2 = m.groups()
    end = pd.Timestamp(int(y2), int(m2), int(d2))
    mm1 = int(m1) if m1 else end.month
    yy1 = int(y1) if y1 else end.year
    start = pd.Timestamp(yy1, mm1, int(d1))
    if start > end:                    # "29 - 05.05.2024": the start is in the previous month
        start = start - pd.DateOffset(months=1)
    if (end - start).days > 10:        # not a week
        return None
    return start, end, "weekly"


def calendar():
    d = json.load(open(os.path.join(HERE, "ckan_igi_2026-12-09.json"), encoding="utf-8"))["result"]["results"]
    rows = []
    for p in d:
        title = p["title"]
        for r in p["resources"]:
            src = [title, r.get("name") or ""] if title.upper().startswith(("PERIOADA", "LUNA")) else [r.get("name") or "", title]
            per = next((x for x in (period(s) for s in src) if x), None)
            if per and per[1].year >= 2022:
                rows.append(dict(start=per[0], end=per[1], kind=per[2], published=pd.Timestamp(r["created"][:10]),
                                 title=title[:70], file=(r.get("name") or "")[:60]))
    df = pd.DataFrame(rows).sort_values(["start", "published"]).drop_duplicates(["start", "end"], keep="first")
    return df.reset_index(drop=True)


def month_stats(df, ref, w0, w1, d0):
    """A month counts as released when every day of it is covered by files uploaded by `ref`;
    its lag is the upload of the last file needed minus the end of the month."""
    x = df[df.published <= ref]
    out = []
    for m in pd.period_range(w0, w1, freq="M"):
        a, b = m.start_time.normalize(), m.end_time.normalize()
        days = pd.date_range(a, b)
        cov = pd.Series(False, index=days)
        last = None
        for _, f in x[(x.start <= b) & (x.end >= a)].iterrows():
            cov[(days >= f.start) & (days <= f.end)] = True
            last = f.published if last is None else max(last, f.published)
        full = bool(cov.all())
        out.append(dict(month=str(m), share_of_days=round(float(cov.mean()), 2), released=full,
                        lag_days=(last - b).days if full else None))
    t = pd.DataFrame(out)
    lags = t[(pd.PeriodIndex(t.month, freq="M").start_time >= d0) & t.released].lag_days
    return t, float(t.released.mean()), float(lags.median()), int(t.released.sum()), len(t)


if __name__ == "__main__":
    df = calendar()
    print(len(df), "periods;", df.kind.value_counts().to_dict())
    for name, a in [("today", (pd.Timestamp("2026-11-24"), "2024-11", "2026-10", pd.Timestamp("2025-11-01"))),
                    ("past", (pd.Timestamp("2024-11-24"), "2022-11", "2024-10", pd.Timestamp("2023-11-01")))]:
        t, reg, lag, n, N = month_stats(df, *a)
        print(f"{name}: {n}/{N} months released, median month lag {lag:g} days")
        print(t[~t.released].to_string(index=False))
