
# Paket für Bearbeitung von Tabellen
import pandas as pd

# Paket
## zuvor !pip install plotly
## ggf. auch !pip install nbformat
import plotly.express as px
import numpy as np


def read_my_csv():
    # Einlesen eines Dataframes
    ## "\t" steht für das Trennzeichen in der txt-Datei (Tabulator anstelle von Beistrich)
    ## header = None: es gibt keine Überschriften in der txt-Datei
    df = pd.read_csv("data/ekg_data/01_Ruhe.txt", sep="\t", header=None)

    # Setzt die Columnnames im Dataframe
    df.columns = ["Messwerte in mV","Zeit in ms"]
    
    # Gibt den geladen Dataframe zurück
    return df

def read_activity_csv():
    df = pd.read_csv("data/activities/activity.csv")
    df["time_in_seconds"] = np.arange(len(df))
    df["time_in_minutes"] = df["time_in_seconds"]/60
    return df 


def make_plot(df):

    # Erstellte einen Line Plot, der ersten 2000 Werte mit der Zeit aus der x-Achse
    fig = px.line(df.head(2000), x= "Zeit in ms", y="Messwerte in mV")
    return fig

def make_power_hr_plot(df, hr_max=None):
    if hr_max is not None:
        df = add_zones(df.copy(), hr_max)

    fig = px.line(df, x="time_in_minutes", y=["PowerOriginal", "HeartRate"])

    if "zone" in df.columns:
        zone_colors = {
            "Zone 1": "#0cfb78",
            "Zone 2": "#230de5",
            "Zone 3": "#de11ae",
            "Zone 4": "#ea660e",
            "Zone 5": "#c3e80a",
        }
        shapes = []
        annotations = []
        legend_x = 0.02
        legend_y = 1.08
        box_width = 0.11
        box_height = 0.03

        for i, (zone, color) in enumerate(zone_colors.items()):
            x0 = legend_x + i * box_width
            x1 = x0 + box_width * 0.6
            shapes.append({
                "type": "rect",
                "xref": "paper",
                "yref": "paper",
                "x0": x0,
                "x1": x1,
                "y0": legend_y,
                "y1": legend_y + box_height,
                "fillcolor": color,
                "opacity": 0.9,
                "line": {"width": 0},
                "layer": "above",
            })
            annotations.append({
                "x": (x0 + x1) / 2,
                "y": legend_y - 0.01,
                "xref": "paper",
                "yref": "paper",
                "text": zone,
                "showarrow": False,
                "font": {"size": 10},
                "xanchor": "center",
                "yanchor": "top",
            })

        current_zone = None
        start_x = None

        for _, row in df.iterrows():
            if current_zone is None:
                current_zone = row["zone"]
                start_x = row["time_in_minutes"]
                continue
            if row["zone"] != current_zone:
                shapes.append({
                    "type": "rect",
                    "xref": "x",
                    "yref": "paper",
                    "x0": start_x,
                    "x1": row["time_in_minutes"],
                    "y0": 0,
                    "y1": 1,
                    "fillcolor": zone_colors.get(current_zone, "#ffffff"),
                    "opacity": 0.2,
                    "line": {"width": 0},
                    "layer": "below",
                })
                current_zone = row["zone"]
                start_x = row["time_in_minutes"]

        if current_zone is not None:
            shapes.append({
                "type": "rect",
                "xref": "x",
                "yref": "paper",
                "x0": start_x,
                "x1": df["time_in_minutes"].iloc[-1],
                "y0": 0,
                "y1": 1,
                "fillcolor": zone_colors.get(current_zone, "#ffffff"),
                "opacity": 0.2,
                "line": {"width": 0},
                "layer": "below",
            })
        fig.update_layout(shapes=shapes, annotations=annotations, margin={"t": 140})

    return fig

def add_zones(df_activity, hr_max):
    df = df_activity.copy()

    def zone_label(hr):
        if hr < 0.6 * hr_max:
            return "Zone 1"
        elif hr < 0.7 * hr_max:
            return "Zone 2"
        elif hr < 0.8 * hr_max:
            return "Zone 3"
        elif hr < 0.9 * hr_max:
            return "Zone 4"
        else:
            return "Zone 5"

    df["zone"] = df["HeartRate"].apply(zone_label)
    df["zone_1"] = df["zone"] == "Zone 1"
    df["zone_2"] = df["zone"] == "Zone 2"
    df["zone_3"] = df["zone"] == "Zone 3"
    df["zone_4"] = df["zone"] == "Zone 4"
    df["zone_5"] = df["zone"] == "Zone 5"

    return df  




    