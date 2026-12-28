import streamlit as st
import plotly.graph_objects as go
from data import snapshot, COUNTRIES, YEARS, url
from report import report

st.set_page_config(page_title="Africa | Health systems", layout="wide")
try:
    df = snapshot()
except (OSError, ValueError, KeyError):
    st.error("The World Bank snapshot is missing or invalid. Comparisons are paused.")
    st.stop()

st.caption("AFRICA   /   HEALTH SYSTEMS                                       •   2010–2024")
st.title("Compare health systems")
st.write("Explore spending, population health and service capacity in Kenya, Nigeria and South Africa.")
with st.sidebar:
    st.subheader("Compare")
    group = st.radio("Topic",["Financing","Outcomes","Capacity","Disease indicators","Population & economy"])
    limits = {"Financing":(0,3),"Outcomes":(3,7),"Capacity":(7,10),"Disease indicators":(10,12),"Population & economy":(12,14)}
    start,end=limits[group]
    indicators=df.drop_duplicates("code").set_index("code").indicator.to_dict()
    code=st.selectbox("Indicator", list(indicators)[start:end],format_func=indicators.get)
    countries=st.multiselect("Countries",COUNTRIES,default=COUNTRIES)
    lo,hi=st.slider("Year range",YEARS[0],YEARS[-1],(YEARS[0],YEARS[-1]))
    st.caption("World Bank • World Development Indicators")
    st.markdown(f"[Indicator definition](https://data.worldbank.org/indicator/{code})")
    st.markdown("[Project files](https://github.com/Mwauramos/Health-and-Population-Analysis-for-Kenya-Nigeria-and-South-Africa)")
if not countries:
    st.info("Select at least one country in the sidebar.")
    st.stop()
rows=df[(df.code==code)&df.country.isin(countries)&df.year.between(lo,hi)]
table=rows.pivot(index="year",columns="country",values="value")[countries]
common=table.dropna()
st.subheader(indicators[code])
st.caption(f"World Bank • Updated {rows.source_updated.iloc[0]} • {rows.value.count()} of {len(rows)} country-year values available")
if common.empty:
    st.info("No year in this range has a value for every selected country. Widen the range or change the selection.")
else:
    yr=int(common.index.max())
    st.write(f"**{yr}**  ·  Latest year available for all selected countries")
    for col,country in zip(st.columns(len(countries)),countries):
        col.metric(country,f"{common.loc[yr,country]:,.2f}",border=True)
trend,coverage,export=st.tabs(["Trend","Data coverage","Download"])
with trend:
    if rows.value.notna().any():
        chart=go.Figure()
        for country in countries:
            chart.add_scatter(x=table.index.tolist(),y=[None if v!=v else v for v in table[country]],name=country,
                              connectgaps=False, mode="lines+markers",marker_symbol=["circle","square","diamond"][COUNTRIES.index(country)],
                              hovertemplate="%{x} · %{y:,.2f}<extra>%{fullData.name}</extra>")
        chart.update_layout(height=380,margin=dict(t=16,l=8,r=10,b=8),legend=dict(orientation="h",y=-.16),hovermode="x unified")
        chart.update_xaxes(tickformat="d",dtick=2 if hi-lo>8 else 1,range=[lo-.25,hi+.25])
        st.plotly_chart(chart,width="stretch")
    else:
        st.warning("No published values for this selection.")
    st.caption("Gaps mark missing values. Published estimates are included. Current US dollar values are not inflation-adjusted.")
with coverage:
    st.write("Blank cells indicate missing World Bank values. No interpolation or synthetic substitution is applied.")
    st.dataframe(table,width="stretch")
    st.markdown(f"[Inspect source records]({url(code)})")
with export:
    st.write("Both downloads reflect the selected countries, years and indicator.")
    st.download_button("Download CSV",rows.to_csv(index=False),f"{code}.csv","text/csv")
    st.download_button("Download PDF",report(rows),f"{code}.pdf","application/pdf")
