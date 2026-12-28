# Africa Health Systems Comparative Analysis

[Open Streamlit](https://health-and-population-analysis-for-kenya-nigeria-and-south-afr.streamlit.app/) · [World Bank WDI](https://databank.worldbank.org/source/world-development-indicators)

Compare Kenya, Nigeria and South Africa over 2010–2024. The World Bank snapshot updated 16 December 2026 covers 14 indicators, 548 published values and 82 gaps across 630 country-year-indicator combinations. Some published values are modelled estimates. Check the linked series metadata and third-party attribution before reuse.

The summary uses the latest common year in the selection. For example, 2024 current health spending per person was missing for all three countries in this snapshot, so the default comparison uses 2023. Charts break at missing values. Exports keep the full selection including gaps.

The previous UHC code SH.UHC.SRVS.CV.XD returned World Bank error 175. It is excluded pending a verified replacement. No random data, forward fills or interpolated values are substituted.

Install with python -m pip install -r requirements.txt and launch with python -m streamlit run app.py. Run python -m unittest before release. To update deliberately, run python refresh.py with curl installed. Review the CSV diff, coverage and source dates before updating tests and documentation. The app only reads the bundled snapshot. Source URLs are constructed in data.py.
