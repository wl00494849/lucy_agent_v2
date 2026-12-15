from google.oauth2 import service_account
from googleapiclient.discovery import build
from langchain_core.tools import StructuredTool
from src.agents.tools.schema import CreateGoogleCalender
from src.core.config import settings
import os
import logging

class GoogleTool():
    def __init__(self):
        self.USER_EMAIL = settings.USER_GOOGLE_EMAIL
        self.GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS") or "credentials.json"
        self.creds = service_account.Credentials.from_service_account_file(
            self.GOOGLE_APPLICATION_CREDENTIALS,
            scopes=["https://www.googleapis.com/auth/calendar"],
        )   
        self.service = build("calendar", "v3", credentials=self.creds)

    def get_tools(self) -> list[StructuredTool]:
        return [
            StructuredTool.from_function(func=self.create_calendar_event, args_schema=CreateGoogleCalender),
        ]

    def create_calendar_event(
            self,
            summary: str,
            start_time: str,
            end_time: str,
            description: str = ""
    )->str:
        """
        Create calendar schedule.
        """
        try:

            event_body = {
                "summary": summary,
                "description": description,
                "start": {
                    "dateTime": start_time,
                    "timeZone": "Asia/Taipei",
                },
                "end": {
                    "dateTime": end_time,
                    "timeZone": "Asia/Taipei",
                }
            }
            
            created_event = self.service.events().insert(
                calendarId=self.USER_EMAIL,
                body=event_body,
                sendUpdates="all"
            ).execute()

            return f"Event created success：{created_event.get('htmlLink')}"
        except Exception as exc:
            logging.exception(exc)
            return f"Event created failed:{exc}"
