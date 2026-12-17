"""Train a phishing URL classifier from a CSV with columns url,label (1 = phishing)."""
import sys
from urllib.parse import urlsplit
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GroupShuffleSplit

def host(url):
    return urlsplit(url if "://" in url else "http://" + url).hostname or ""

def features(url):
    h = host(url)
    return {"length": len(url), "host_length": len(h), "dots": h.count("."),
            "hyphens": h.count("-"), "digits": sum(c.isdigit() for c in url),
            "has_at": int("@" in url), "ip_host": int(h.replace(".", "").isdigit()),
            "punycode": int("xn--" in h)}

def main(path):
    df = pd.read_csv(path).dropna().drop_duplicates("url")
    X = pd.DataFrame([features(u) for u in df.url])
    # keep each host entirely in train or test, to avoid leakage
    split = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=0)
    tr, te = next(split.split(X, df.label, groups=df.url.map(host)))
    model = RandomForestClassifier(n_estimators=200, random_state=0).fit(X.iloc[tr], df.label.iloc[tr])
    print(classification_report(df.label.iloc[te], model.predict(X.iloc[te])))
    print(pd.Series(model.feature_importances_, X.columns).sort_values(ascending=False))

if __name__ == "__main__":
    main(sys.argv[1])
