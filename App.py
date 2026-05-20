import streamlit as st

st.title("Sentinel-2 Downloader")

start_date = st.date_input("Tanggal Awal")
end_date = st.date_input("Tanggal Akhir")

cloud = st.slider(
    "Cloud Percentage",
    0,
    100,
    20
)

uploaded_file = st.file_uploader(
    "Upload AOI",
    type=["geojson", "shp", "zip"]
)

import ee

ee.Initialize(project='ee-thoriqbaihaqi00')

import geopandas as gpd

gdf = gpd.read_file(uploaded_file)

AOI = geemap.geopandas_to_ee(gdf)

collection = (
    ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
    .filterDate(str(start_date), str(end_date))
    .filterBounds(AOI)
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', cloud))
)

image = collection.median().clip(AOI)

import geemap.foliumap as geemap

Map = geemap.Map()

Map.addLayer(
    image,
    {
        'bands': ['B4','B3','B2'],
        'min':0,
        'max':0.3
    },
    'Sentinel'
)

Map.to_streamlit()

url = image.getDownloadURL({
    'scale':10,
    'region':AOI.geometry()
})

st.link_button(
    "Download TIFF",
    url
)