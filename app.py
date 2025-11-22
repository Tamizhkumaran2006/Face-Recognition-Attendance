import streamlit as st
import pandas as pd
import time 
from datetime import datetime
import os

ts=time.time()
date=datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
timestamp=datetime.fromtimestamp(ts).strftime("%H:%M-%S")

from streamlit_autorefresh import st_autorefresh

count = st_autorefresh(interval=2000, limit=100, key="fizzbuzzcounter")

if count == 0:
    st.write("Count is zero")
elif count % 3 == 0 and count % 5 == 0:
    st.write("FizzBuzz")
elif count % 3 == 0:
    st.write("Fizz")
elif count % 5 == 0:
    st.write("Buzz")
else:
    st.write(f"Count: {count}")


csv_path = os.path.join("Attendance", "Attendance_" + date + ".csv")
if os.path.exists(csv_path):
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        # If file exists but is unreadable, show an empty dataframe and the error
        st.error(f"Couldn't read attendance file: {e}")
        df = pd.DataFrame(columns=["NAME", "TIME"])
else:
    # If today's attendance file doesn't exist yet, create an empty one so the app doesn't crash
    df = pd.DataFrame(columns=["NAME", "TIME"])
    try:
        os.makedirs(os.path.dirname(csv_path), exist_ok=True)
        df.to_csv(csv_path, index=False)
    except Exception:
        # Non-fatal: if we can't write the file, continue with an in-memory empty dataframe
        pass

st.dataframe(df.style.highlight_max(axis=0))