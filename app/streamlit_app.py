from pathlib import Path
import pandas as pd
import streamlit as st

root=Path(__file__).resolve().parents[1]
st.set_page_config(page_title="Credit review pilot",layout="wide")
st.title("Credit review pilot")
st.caption("Four-week shadow evaluation | Illustrative assumptions in CNY")
st.write("Keep lending decisions unchanged. Compare analyst time at equal staffing. Count only the share of released capacity that can be used elsewhere.")
decision,evidence=st.tabs(["Pilot economics","Equity research"])
with decision:
    a,b=st.columns(2)
    n=a.number_input("Applications in four weeks",0,10000000,10000)
    minutes=a.slider("Minutes saved per application",-5.0,10.0,2.0,0.25)
    rate=a.number_input("Loaded analyst cost per hour",0,10000,120)
    share=a.slider("Usable share of time saved (%)",0,100,60)
    setup=b.number_input("One-time pilot cost",0,10000000,18000)
    unit=b.number_input("Variable cost per application",0.0,1000.0,0.4,0.1)
    review=b.number_input("Extra cases requiring manual checks",0,n,min(200,n))
    extra=b.number_input("Extra minutes per check",0,180,5)
    benefit=n*minutes/60*rate*(share/100 if minutes>=0 else 1)
    cost=setup+n*unit+review*extra/60*rate
    net=benefit-cost
    x,y,z=st.columns(3)
    x.metric("Capacity value",f"{benefit:,.0f}")
    y.metric("Total pilot cost",f"{cost:,.0f}")
    z.metric("Net economic value",f"{net:,.0f}")
    st.metric("Scenario ROI",f"{net/cost:.1%}" if cost else "Undefined")
    st.write(f"Break-even time saved per application: {cost*6000/(n*rate*share):.2f} minutes" if n*rate*share else "Break-even time unavailable at zero volume, wage or usable share.")
    st.info("Validate time savings and review quality before expanding." if net>0 else "No positive surplus under these assumptions. Review the cost and staffing assumptions.")
    st.caption("Capacity value is not realized cash savings. Pilot costs include setup, scoring and incremental review. Credit losses and approval outcomes are excluded. Count extra reviews only if excluded from time saved.")
    table=pd.DataFrame({"minutes_saved":[i/4 for i in range(41)]})
    table["net_value"]=table.minutes_saved*n*rate*share/6000-cost
    st.line_chart(table.set_index("minutes_saved"))
    st.download_button("Export sensitivity table",table.to_csv(index=False),"sensitivity.csv")
with evidence:
    st.write("These equity regressions are separate from the credit pilot. The original news sample has zero overlapping months. The supplementary study uses issuer disclosure titles.")
    for name in ["delta_r2","volatility_regime_coef","hml_exposure","cumulative_factors"]:
        path=root/"figures"/(name+".png")
        if path.exists():
            st.image(str(path))
