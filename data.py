"""World Bank WDI snapshot. Missing observations remain missing."""
from pathlib import Path
COUNTRIES = ["Kenya", "Nigeria", "South Africa"]
YEARS = list(range(2010, 2025))

ISO3 = {"Kenya": "KEN", "Nigeria": "NGA", "South Africa": "ZAF"}
ISO3_REV = {v: k for k, v in ISO3.items()}

COUNTRY_COLORS = {
    "Kenya":        "#2563eb",
    "Nigeria":      "#f59e0b",
    "South Africa": "#22c55e",
}

# World Bank indicator codes
INDICATORS = {
    # Financing
    "health_spend_per_cap": "SH.XPD.CHEX.PC.CD",   # Current health exp per capita (USD)
    "health_spend_pct_gdp": "SH.XPD.CHEX.GD.ZS",   # Current health exp (% of GDP)
    "oop_pct_health":       "SH.XPD.OOPC.CH.ZS",    # OOP as % of current health exp
    # Outcomes
    "life_expectancy":      "SP.DYN.LE00.IN",        # Life expectancy at birth
    "u5_mortality":         "SH.DYN.MORT",           # Under-5 mortality rate per 1,000
    "maternal_mortality":   "SH.STA.MMRT",           # Maternal mortality ratio per 100,000
    "immunisation_dtp3":    "SH.IMM.IDPT",           # DTP immunisation (% of children 12-23m)
    # System capacity
    "beds_per_1000":        "SH.MED.BEDS.ZS",        # Hospital beds per 1,000
    "doctors_per_1000":     "SH.MED.PHYS.ZS",        # Physicians per 1,000
    "nurses_per_1000":      "SH.MED.NUMW.P3",        # Nurses and midwives per 1,000
    # Disease
    "hiv_prevalence":       "SH.DYN.AIDS.ZS",        # HIV prevalence (% of pop 15-49)
    "tb_incidence":         "SH.TBS.INCD",           # TB incidence per 100,000
    # Demographic / economic context
    "population_m":         "SP.POP.TOTL",           # Total population
    "gdp_per_capita":       "NY.GDP.PCAP.CD",        # GDP per capita (USD)
}


ROOT = Path(__file__).resolve().parent
def url(code):
    return f'https://api.worldbank.org/v2/country/KEN;NGA;ZAF/indicator/{code}?format=json&date=2010:2024&per_page=100'

def snapshot():
    import pandas as pd
    import math
    df = pd.read_csv(ROOT / "world_bank.csv")
    keys = ['code','iso','year']
    expected = {(c,i,y) for c in INDICATORS.values() for i in ISO3_REV for y in YEARS}
    if df.duplicated(keys).any() or set(df[keys].itertuples(index=False,name=None)) != expected:
        raise ValueError("Unexpected coverage")
    if df.source_updated.isna().any() or df.indicator.isna().any() or not df.value.dropna().map(math.isfinite).all():
        raise ValueError("Invalid snapshot")
    df['country'] = df.iso.map(ISO3_REV)
    return df.sort_values(['country','year'])
