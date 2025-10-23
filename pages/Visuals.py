# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Water Intake Visualizations 💧📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
#st.header("Load Data")

# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.

#1
try:
    csv_data = pd.read_csv("data.csv")
    csv_data["Value"] = pd.to_numeric(csv_data["Value"], errors="coerce")
    if not csv_data.empty:
        st.subheader("CSV Data")
        st.dataframe(csv_data)
    else:
        st.warning("Add data from survey page.")
except Exception:
    st.warning("The data couldn't be loaded.")          
    csv_data = pd.DataFrame(columns=["Category", "Value"])

#2
try:
    if os.path.exists("data.json"):
        with open("data.json", "r") as file:
            json_data = json.load(file)
    else:
        json_data = {"chart_title": "No Data", "data_points": []}
except Exception:
    st.warning("The data couldn't be loaded.")
    json_data = {"chart_title": "No Data", "data_points": []}


# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
st.subheader("Graph 1 - Static Bar Chart: Daily Water Intake") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.
st.write("This bar chart shows how many cups of water you drank each day!")
if not csv_data.empty:
    st.bar_chart(csv_data.set_index("Category")["Value"])
else:
    st.info("Please add data to the Survey to see this bar chart!")

#st.warning("Placeholder for your first graph.")

st.divider()
# GRAPH 2: DYNAMIC GRAPH
st.subheader("Graph 2 - Dynamic Scatter Plot: Water Intake on selected days") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.

st.write("Select the days that you want your water intake date to be displayed on the scatter plot!")

if not csv_data.empty:
    if "selectedDays" not in st.session_state: #NEW
        st.session_state.selectedDays = csv_data["Category"].tolist() #NEW

    selectedDays = st.multiselect("Select Days:",options=csv_data["Category"].tolist(),default=st.session_state.selectedDays)

    st.session_state.selected_days = selectedDays

    if selectedDays:
        selectedCsv = csv_data[csv_data["Category"].isin(selectedDays)]
        # Scatter plot
        st.scatter_chart(selectedCsv.set_index("Category")["Value"]) #NEW
        st.write("Each point on this scatter plot represents the number of cups of water you drank on that specific day.")
    else:
        st.info("Select at least one day to display the chart.")
else:
    st.info("Please add data to the Survey to see this scatter plot!")

#st.warning("Placeholder for your second graph.")
st.divider()

# GRAPH 3: DYNAMIC GRAPH
st.subheader("Graph 3 - Dynamic Line Chart: Your Water Intake vs Average Water Intake") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.

st.write("This line chart compares your water intake with the U.S average water intake, per day.")
st.write("If you'd like to just see a line chart of your data, uncheck the box below!")
if json_data.get("data_points") and not csv_data.empty:
    json_df = pd.DataFrame(json_data["data_points"])
    csv_df = csv_data.copy()

    if "showAverage" not in st.session_state: #NEW
        st.session_state.showAverage = True #NEW

    st.session_state.showAverage = st.checkbox("Show average intake", value=st.session_state.showAverage)

    combinedDf = pd.DataFrame({"Your Intake": csv_df.set_index(csv_df["Category"].str.lower())["Value"]})

    if st.session_state.showAverage:
        combinedDf["Average Intake"] = json_df.set_index(json_df["label"].str.lower())["value"] #NEW

    st.line_chart(combinedDf)#NEW

else:
    st.info("Please add data to the Survey to see this line chart!")

#st.warning("Placeholder for your third graph.")
