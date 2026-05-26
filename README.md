# IntuneUpdateAI

A small sample project that uses MSAL and Microsoft Graph to fetch Intune managed devices, exposes a FastAPI backend, and displays a Streamlit dashboard.

## Setup

1. Create and activate a Python virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Configure `.env` with your Azure credentials:

   ```dotenv
   TENANT_ID=your_tenant_id
   CLIENT_ID=your_client_id
   CLIENT_SECRET=your_client_secret
   OPENAI_API_KEY=your_openai_api_key
   ```

## Run the FastAPI backend

Start the API service from the project root:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The managed devices endpoint will be available at:

- `http://localhost:8000/devices`

## Run the Streamlit dashboard

Start the Streamlit app from the project root:

```powershell
streamlit run dashboard/dashboard.py
```

The dashboard will connect to the FastAPI backend and display:

- total devices
- compliant devices
- non-compliant devices
- device table
- compliance pie chart

## Notes

- The dashboard uses `http://localhost:8000/devices` by default.
- Device data is saved to `data/devices.csv` when the `/devices` endpoint is called.
