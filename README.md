# Abgabe-2 - Interactiver Plot 
Streamlit-Anwedung zur Auswertung von Aktivitätsdaten aus activity.csv. Angezeigt werden Leistungen, Herzfrequenz Zonen (Zone_1 bis Zone_5) auf basis einstellbarer Schwellenwerte.  


---
## Funktionen 
Die Oberfläche ist in drei tabs gegliedert: 

| Tab | Inhalt |
|-----|--------|
|**Data** | Rohdaten als Dataframe |
|**Calculations**|Mittelwert und Maximum der Leistung; Diagramm Leistung und Herzfrequenz über die Zeit|
|**Zone Summary**|Zoneneinteilung nach maximaler Herzfrequenz, farbcodierter Plot, Tabelle mit Verweildauer pro Zone und mittlere Leistung| 

Die Zonen entsprechen Prozenanteilen der maximalen Herzfrequenz (Standart 220, im UI anpassbar). 
Visulaisierung mit Plotly. 

---

## Installation und Start 

Voraussetzungen: **Python 3.14**, **uv**. 

'''bash 
uv install 
uv run streamlit run interactive_plo.py 

Die Anwendung ist unter 'http://localhost:8501/' erreichbar (Port kann abweichen URL siehe Terminal)

Empfohlen wird der Satrt über 'uv run' damit die Abhängigkeiten aus der Projektumgebung verwendet werden. 

---

## Projekstruktur 

''' 

- interactive_plo.py  #Streamlit-App
- activity.csv  #Eingabedaten 
- pyproject.toml  #Abhängigkeiten (UV)
'''

---

## Datenformat 

'activity.csv' muss mindestens folgende Spalten enthalten: 

 - 'HeartRate' - Herzfrequenz (BPM)
 - 'PowerOriginlal' - Leistung(W)

 Weitere Spalten werden nicht ausgwertet. 

---

 ## Abhängigkeiten 
 - **Streamlit** - Web-Oberfläche 
 - **Pandas** - Datenverarbeitung 
 - **Plotly** - Visualisierung 

 ---

 ## Autoren

 - Luisa Grimm 
 - Clara Kerber  

