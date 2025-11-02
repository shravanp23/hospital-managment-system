import os
import requests
import pandas as pd
import streamlit as st

# Config
BACKEND = os.environ.get('BACKEND_URL', 'http://127.0.0.1:5000')
API_BOOKINGS = f"{BACKEND}/api/bookings"

st.set_page_config(page_title='HMS Dashboard', layout='wide')
st.title('Hospital Management - Bookings')

st.sidebar.header('Filters')
email_filter = st.sidebar.text_input('Filter by patient email (optional)')

if st.sidebar.button('Refresh'):
    st.experimental_rerun()

params = {}
if email_filter:
    params['email'] = email_filter

try:
    resp = requests.get(API_BOOKINGS, params=params, timeout=5)
    resp.raise_for_status()
    data = resp.json()
    if not data:
        st.info('No bookings found')
    else:
        df = pd.DataFrame(data)
        # reorder columns for nicer display
        cols = ['pid','email','name','gender','slot','disease','date','time','dept','number']
        df = df[cols]
        st.dataframe(df, use_container_width=True)
except Exception as e:
    st.error(f'Failed to fetch bookings from backend: {e}')

st.markdown('---')
st.markdown('Notes: Streamlit is acting as a read-only dashboard that consumes the Flask JSON API at `/api/bookings`.')
