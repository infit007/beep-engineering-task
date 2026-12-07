"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    p = Path(path)
    if not p.exists():  # fall back to the repo root when called from another cwd
        p = ROOT / path
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = (city or "").strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case/aliases."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role substring and fresher eligibility; sorted newest first."""
    city_key = normalize_city(city).casefold() if city else None
    role_key = role_contains.strip().casefold() if role_contains else None
    out = []
    for j in jobs:
        if fresher_only and not is_fresher(j):
            continue
        if city_key and normalize_city(j["city"]).casefold() != city_key:
            continue
        if role_key and role_key not in j["title"].strip().casefold():
            continue
        out.append(dict(j, city=normalize_city(j["city"])))
    return sorted(out, key=lambda j: j.get("posted_on") or "", reverse=True)
