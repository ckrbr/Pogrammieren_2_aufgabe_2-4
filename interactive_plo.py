import streamlit as st
from read_pandas import read_my_csv
from read_pandas import make_plot
from read_pandas import read_activity_csv
from read_pandas import make_power_hr_plot
from read_pandas import add_zones


# Wo startet sie Zeitreihe
# Wo endet sich
# Was ist die Maximale und Minimale Spannung
# Grafik
tab1, tab2 = st.tabs(["EKG-Data", "Power-Data"])

with tab1:
    st.header("EKG-Data")
    st.write("# My Plot")

    df = read_my_csv()
    fig = make_plot(df)

    st.plotly_chart(fig)

    

with tab2:
    st.header("Power-Data")

    df = read_activity_csv()
    hr_max = st.number_input("Maximale Herzfrequenz", min_value=0, max_value=300, value=190, step=1)
    df_with_zones = add_zones(df.copy(), hr_max)
    figure = make_power_hr_plot(df_with_zones, hr_max=hr_max)

    st.plotly_chart(figure, use_container_width=True)
    st.write("Maximale Herzfrequenz:", hr_max)

    zone_summary = (
        df_with_zones.groupby("zone")
        .agg(
            count=("zone", "size"),
            duration_min=("time_in_seconds", lambda x: round(len(x) / 60, 2)),
            avg_power=("PowerOriginal", "mean")
        )
        .reset_index()
    )
    zone_summary["avg_power"] = zone_summary["avg_power"].round(1)
    zone_summary = zone_summary.sort_values("zone")

    st.write("Zeit und durchschnittliche Leistung pro Zone")
    st.table(zone_summary[["zone", "count", "duration_min", "avg_power"]])
