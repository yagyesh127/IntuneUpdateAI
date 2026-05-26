import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000/devices"


def fetch_devices():
    response = requests.get(API_URL)
    response.raise_for_status()
    payload = response.json()
    return payload.get("devices", [])


def format_dataframe(devices):
    df = pd.DataFrame(devices)
    if "lastSyncDateTime" in df.columns:
        df["lastSyncDateTime"] = pd.to_datetime(df["lastSyncDateTime"], errors="coerce")
    return df


def run_dashboard():
    st.set_page_config(page_title="Intune Update AI Dashboard", layout="wide")
    st.title("Intune Managed Devices")

    st.sidebar.header("Settings")
    st.sidebar.write("Fetch devices from FastAPI `/devices` endpoint.")

    try:
        devices = fetch_devices()
    except requests.RequestException as exc:
        st.error(f"Unable to fetch devices from API: {exc}")
        return

    if not devices:
        st.warning("No managed devices returned from the API.")
        return

    df = format_dataframe(devices)
    total_devices = len(df)
    compliant_count = int((df["complianceState"] == "compliant").sum()) if "complianceState" in df.columns else 0
    non_compliant_count = total_devices - compliant_count

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Devices", total_devices)
    col2.metric("Compliant Devices", compliant_count)
    col3.metric("Non-compliant Devices", non_compliant_count)

    st.subheader("Managed Device Inventory")
    st.dataframe(df)

    st.subheader("Compliance Distribution")
    compliance_summary = df["complianceState"].fillna("unknown").value_counts().reset_index()
    compliance_summary.columns = ["Compliance State", "Count"]

    st.plotly_chart(
        {
            "data": [
                {
                    "values": compliance_summary["Count"].tolist(),
                    "labels": compliance_summary["Compliance State"].tolist(),
                    "type": "pie",
                    "hole": 0.4,
                }
            ],
            "layout": {
                "margin": {"t": 0, "b": 0, "l": 0, "r": 0},
                "legend": {"orientation": "h", "x": 0.2, "y": -0.1},
            },
        },
        use_container_width=True,
    )
