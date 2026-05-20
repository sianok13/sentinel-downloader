import streamlit as st
from google.oauth2 import service_account
import ee

credentials = service_account.Credentials.from_service_account_info(
    st.secrets["gcp_service_account"],
    scopes=["https://www.googleapis.com/auth/cloud-platform"],
)

ee.Initialize(credentials, project='ee-thoriqbaihaqi00')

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
