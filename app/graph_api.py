# Microsoft Graph API helper functions for IntuneUpdateAI

import os
import requests
import pandas as pd
from dotenv import load_dotenv
from msal import ConfidentialClientApplication


class GraphAPI:
    def __init__(self, scope=None, env_path=".env"):
        self.env_path = env_path
        self._load_env()

        self.tenant_id = os.getenv("TENANT_ID")
        self.client_id = os.getenv("CLIENT_ID")
        self.client_secret = os.getenv("CLIENT_SECRET")
        self.scope = scope or ["https://graph.microsoft.com/.default"]
        self.authority = f"https://login.microsoftonline.com/{self.tenant_id}"
        self.app = ConfidentialClientApplication(
            client_id=self.client_id,
            client_credential=self.client_secret,
            authority=self.authority,
        )
        self.access_token = None

    def _load_env(self):
        load_dotenv(self.env_path)

    def authenticate(self):
        if not all([self.tenant_id, self.client_id, self.client_secret]):
            raise ValueError(
                "TENANT_ID, CLIENT_ID, and CLIENT_SECRET must be set in the .env file."
            )

        result = self.app.acquire_token_silent(self.scope, account=None)
        if not result:
            result = self.app.acquire_token_for_client(scopes=self.scope)

        if "access_token" not in result:
            error_message = result.get("error_description") or result.get("error")
            raise RuntimeError(f"MSAL authentication failed: {error_message}")

        self.access_token = result["access_token"]
        return self.access_token

    def _get_headers(self):
        if not self.access_token:
            self.authenticate()

        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    def get_updates(self):
        url = "https://graph.microsoft.com/v1.0/deviceManagement/softwareUpdates"
        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()
        return response.json()

    def get_managed_devices(self):
        url = "https://graph.microsoft.com/v1.0/deviceManagement/managedDevices"
        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()

        payload = response.json()
        devices = []

        for item in payload.get("value", []):
            device = {
                "deviceName": item.get("deviceName"),
                "operatingSystem": item.get("operatingSystem"),
                "complianceState": item.get("complianceState"),
                "osVersion": item.get("osVersion"),
                "manufacturer": item.get("manufacturer"),
                "model": item.get("model"),
                "lastSyncDateTime": item.get("lastSyncDateTime"),
            }
            devices.append(device)

        df = pd.DataFrame(devices)
        df.to_csv("data/devices.csv", index=False)
        return devices
