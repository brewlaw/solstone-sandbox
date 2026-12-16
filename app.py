import pandas as pd, glob, os

files = sorted(glob.glob("CO_Regulatory_Mapping*.csv"))
print("Found files:", files)

for fname in ["CO_Regulatory_Mapping_Statutes.csv", "CO_Regulatory_Mapping_Regulations.csv", "CO_Regulatory_Mapping_Guidance.csv", "CO_Regulatory_Mapping_CO-Guidance.csv", "CO_Regulatory_Mapping_FAQs.csv", "CO_Regulatory_Mapping_CO-FAQs.csv"]:
    if os.path.exists(fname):
        df = pd.read_csv(fname, dtype=str).fillna("")
        print(f"\n=== {fname} (rows={len(df)}, cols={list(df.columns)}) ===")
        mask = df.apply(lambda r: r.astype(str).str.contains("44-3-407|44-3-406|47-924|nonresident|self-distribut|wholesal|ship", case=False, na=False).any(), axis=1)
        sub = df[mask]
        print(f"Matching rows: {len(sub)}")
        for _, r in sub.head(5).iterrows():
            print({k: v[:220] for k, v in r.to_dict().items() if v.strip()})
