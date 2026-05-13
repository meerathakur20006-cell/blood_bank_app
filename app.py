import streamlit as st
import folium
from streamlit_folium import st_folium
import geocoder
import streamlit.components.v1 as components

from hospitals import find_nearby_hospitals
from geocode import city_to_coordinates
from utils import calculate_distance
from blood_service import get_blood_info

st.set_page_config(page_title="Emergency Blood Bank Finder", layout="wide")

st.title("🚑 Emergency Blood Bank & Hospital Finder")

# ---------- TABLE STYLE ----------

st.markdown("""
<style>

.custom-table{
width:100%;
border-collapse: collapse;
font-family: Arial;
}

.custom-table th{
background-color:#2563EB;
color:white;
padding:12px;
text-align:left;
font-size:16px;
}

.custom-table td{
background-color:white;
color:black;
padding:10px;
border-bottom:1px solid #ddd;
font-size:15px;
}

.custom-table tr:hover td{
background-color:#f2f2f2;
}

.custom-link{
color:#2563EB;
font-weight:bold;
text-decoration:none;
}

.custom-link:hover{
text-decoration:underline;
}

</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------

if "page" not in st.session_state:
    st.session_state.page = "search"

if "lat" not in st.session_state:
    st.session_state.lat = None

if "lon" not in st.session_state:
    st.session_state.lon = None

if "hospitals" not in st.session_state:
    st.session_state.hospitals = []

if "blood_group" not in st.session_state:
    st.session_state.blood_group = None

if "page_index" not in st.session_state:
    st.session_state.page_index = 0


# =========================================================
# SEARCH PAGE
# =========================================================

if st.session_state.page == "search":

    st.subheader("Find Emergency Blood Bank")

    location_method = st.radio(
        "Choose Location Method",
        ["Auto Detect Location", "Enter City Name"]
    )

    # ---------- AUTO LOCATION ----------

    if location_method == "Auto Detect Location":

        if st.button("Detect My Location"):

            g = geocoder.ip('me')

            if g.latlng:
                st.session_state.lat = g.latlng[0]
                st.session_state.lon = g.latlng[1]
                st.success("Location detected")
            else:
                st.error("Unable to detect location")

    # ---------- CITY SEARCH ----------

    else:

        city = st.text_input("Enter City Name")

        if st.button("Get Location"):

            lat, lon = city_to_coordinates(city)

            if lat:
                st.session_state.lat = lat
                st.session_state.lon = lon
                st.success("Location found")
            else:
                st.error("City not found")

    st.divider()

    blood_group = st.selectbox(
        "Select Required Blood Group",
        ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
    )

    st.session_state.blood_group = blood_group

    st.divider()

    if st.button("🔎 Find Nearby Hospitals", use_container_width=True):

        if st.session_state.lat and st.session_state.lon:

            hospitals = find_nearby_hospitals(
                st.session_state.lat,
                st.session_state.lon
            )

            if not hospitals:
                st.error("Hospital service temporarily unavailable.")
                st.stop()

            available_hospitals = []
            unavailable_hospitals = []

            for hospital in hospitals:

                distance = calculate_distance(
                    st.session_state.lat,
                    st.session_state.lon,
                    hospital["lat"],
                    hospital["lon"]
                )

                hospital["distance_km"] = round(distance, 2)

                blood_info = get_blood_info(
                    hospital["name"],
                    st.session_state.blood_group
                )

                if blood_info:
                    hospital["blood_units"] = blood_info["units_available"]
                    hospital["doctor"] = blood_info["doctor_on_duty"]
                    available_hospitals.append(hospital)

                else:
                    hospital["blood_units"] = "N/A"
                    hospital["doctor"] = "N/A"
                    unavailable_hospitals.append(hospital)

            available_hospitals.sort(key=lambda x: x["distance_km"])
            unavailable_hospitals.sort(key=lambda x: x["distance_km"])

            st.session_state.hospitals = available_hospitals + unavailable_hospitals

            st.session_state.page = "results"
            st.session_state.page_index = 0

            st.rerun()

        else:
            st.warning("Please enter or detect location first")


# =========================================================
# RESULTS PAGE
# =========================================================

elif st.session_state.page == "results":

    col1, col2 = st.columns([1,5])

    with col1:
        if st.button("⬅ Search Again"):

            st.session_state.page = "search"
            st.session_state.hospitals = []
            st.session_state.page_index = 0

            st.rerun()

    with col2:
        st.subheader("Nearby Hospitals")

    st.success("Hospitals with required blood group are shown first.")

    # ---------- PAGINATION ----------

    page_size = 5
    start = st.session_state.page_index * page_size
    end = start + page_size

    hospitals_page = st.session_state.hospitals[start:end]

    # ---------- TABLE ----------

    table_html = """
<style>

body {
    margin:0;
    padding:0;
}

.table-container{
    width:100%;
    font-family: Arial, sans-serif;
}

.custom-table{
    width:100%;
    border-collapse: collapse;
    border-radius:8px;
    overflow:hidden;
}

.custom-table thead tr{
    background-color:#2563EB;
    color:white;
}

.custom-table th{
    padding:14px;
    text-align:left;
    font-size:16px;
}

.custom-table td{
    padding:12px;
    background-color:white;
    color:black;
    border-bottom:1px solid #e5e7eb;
    font-size:15px;
}

.custom-table tr:hover td{
    background-color:#f3f4f6;
}

.custom-link{
    color:#2563EB;
    font-weight:600;
    text-decoration:none;
}

.custom-link:hover{
    text-decoration:underline;
}

</style>

<div class="table-container">

<table class="custom-table">

<thead>
<tr>
<th>#</th>
<th>Hospital Name</th>
<th>Blood Units</th>
<th>Doctor On Duty</th>
</tr>
</thead>

<tbody>
"""

    for i, hospital in enumerate(hospitals_page, start=start+1):

        units = hospital["blood_units"]
        doctor = hospital["doctor"]

        maps_url = f"https://www.google.com/maps/dir/?api=1&destination={hospital['lat']},{hospital['lon']}"

        table_html += f"""
<tr>
<td>{i}</td>
<td><a class="custom-link" href="{maps_url}" target="_blank">{hospital['name']}</a></td>
<td>{units}</td>
<td>{doctor}</td>
</tr>
"""

    table_html += """
</tbody>
</table>
</div>
"""

    components.html(table_html, height=350, scrolling=True)

    # ---------- PAGINATION BUTTONS ----------

    col1, col2, col3 = st.columns([1,2,1])

    with col1:
        if st.session_state.page_index > 0:
            if st.button("⬅ Previous"):
                st.session_state.page_index -= 1
                st.rerun()

    with col3:
        if end < len(st.session_state.hospitals):
            if st.button("Next ➡"):
                st.session_state.page_index += 1
                st.rerun()

    st.divider()

    # ---------- MAP ----------

    m = folium.Map(
        location=[st.session_state.lat, st.session_state.lon],
        zoom_start=12
    )

    folium.Marker(
        [st.session_state.lat, st.session_state.lon],
        popup="Your Location",
        icon=folium.Icon(color="blue")
    ).add_to(m)

    for hospital in hospitals_page:

        maps_url = f"https://www.google.com/maps/dir/?api=1&destination={hospital['lat']},{hospital['lon']}"

        folium.Marker(
            [hospital["lat"], hospital["lon"]],
            popup=f"<a href='{maps_url}' target='_blank'>{hospital['name']}</a>",
            icon=folium.Icon(color="red")
        ).add_to(m)

    st_folium(m, width=900, height=500)