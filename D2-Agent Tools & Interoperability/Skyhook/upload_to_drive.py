#!/usr/bin/env python3
"""
Google Drive File Uploader
A CLI script to upload files to Google Drive using Google Drive API v3.
"""

import os
import sys
import argparse
import mimetypes
from pathlib import Path

# Google API libraries
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

# Scopes required to upload files to Google Drive.
# 'https://www.googleapis.com/auth/drive.file' is recommended as it allows
# the app to create and edit files that it has created/opened.
SCOPES = ["https://www.googleapis.com/auth/drive.file"]


def get_credentials(credentials_path="credentials.json", token_path="token.json"):
    """
    Authenticate the user and return Drive credentials.
    Loads existing token.json if present, otherwise starts OAuth2 flow.
    """
    creds = None
    
    # The file token.json stores the user's access and refresh tokens
    if os.path.exists(token_path):
        try:
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        except Exception as e:
            print(f"Warning: Failed to load token file {token_path}: {e}")

    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Access token expired. Refreshing token...")
            try:
                creds.refresh(Request())
            except Exception as e:
                print(f"Error refreshing access token: {e}")
                creds = None
        
        if not creds:
            if not os.path.exists(credentials_path):
                print(f"Error: Credentials file not found at '{credentials_path}'.")
                print("Please download credentials.json (OAuth Client ID for Desktop) from Google Cloud Console.")
                print("Follow the guide in the README.md to configure it.")
                sys.exit(1)

            print("Starting authentication flow... A browser window should open.")
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(token_path, "w") as token_file:
                token_file.write(creds.to_json())
                print(f"Saved authentication token to '{token_path}'")

    return creds


def draw_progress_bar(percent, width=45):
    """
    Prints a simple terminal progress bar.
    """
    filled_len = int(width * percent)
    try:
        "█".encode(sys.stdout.encoding or 'ascii')
        fill_char = "█"
    except UnicodeEncodeError:
        fill_char = "#"
    bar = fill_char * filled_len + "-" * (width - filled_len)
    percent_str = f"{int(percent * 100)}%"
    sys.stdout.write(f"\rUpload progress: |{bar}| {percent_str}")
    sys.stdout.flush()


def upload_file(file_path, drive_filename=None, folder_id=None, credentials_path="credentials.json", token_path="token.json", mimetype=None):
    """
    Uploads a file to Google Drive using Drive API v3.
    """
    local_path = Path(file_path)
    if not local_path.exists():
        print(f"Error: Local file '{file_path}' does not exist.")
        return None

    if not local_path.is_file():
        print(f"Error: '{file_path}' is a directory. This script only uploads individual files.")
        return None

    # Determine filename on Drive
    if not drive_filename:
        drive_filename = local_path.name

    # Determine MIME type
    if not mimetype:
        mimetype, _ = mimetypes.guess_type(str(local_path))
        if not mimetype:
            # Default to octet-stream if type cannot be guessed
            mimetype = "application/octet-stream"
            print(f"MIME type could not be determined. Defaulting to: {mimetype}")
        else:
            print(f"Auto-detected MIME type: {mimetype}")
    else:
        print(f"Using specified MIME type: {mimetype}")

    print(f"Authenticating...")
    creds = get_credentials(credentials_path, token_path)

    try:
        # Build the Drive API client
        service = build("drive", "v3", credentials=creds)

        # File metadata
        file_metadata = {
            "name": drive_filename
        }
        
        # If folder ID is specified, set parents
        if folder_id:
            file_metadata["parents"] = [folder_id]
            print(f"Target Google Drive Folder ID: {folder_id}")

        print(f"Uploading '{local_path.name}' as '{drive_filename}'...")

        # Prepare the media uploader
        # Using a chunk size of 1MB for progress reporting. Adjust if needed.
        chunk_size = 1024 * 1024
        media = MediaFileUpload(
            str(local_path), 
            mimetype=mimetype, 
            resumable=True, 
            chunksize=chunk_size
        )

        request = service.files().create(
            body=file_metadata, 
            media_body=media, 
            fields="id, name, webViewLink"
        )

        response = None
        
        # Upload chunk by chunk to report progress
        while response is None:
            status, response = request.next_chunk()
            if status:
                draw_progress_bar(status.progress())
        
        # Clear the progress bar line and complete
        sys.stdout.write("\r")
        sys.stdout.write(" " * 80)
        sys.stdout.write("\r")
        
        try:
            "✓".encode(sys.stdout.encoding or 'ascii')
            check_mark = "✓"
        except UnicodeEncodeError:
            check_mark = "[OK]"
        print(f"{check_mark} Upload completed successfully!")
        print(f"File Name: {response.get('name')}")
        print(f"File ID:   {response.get('id')}")
        print(f"Link:      {response.get('webViewLink')}")
        
        return response.get("id")

    except HttpError as error:
        print(f"\nAPI Error occurred during upload: {error}")
        return None
    except Exception as error:
        print(f"\nAn unexpected error occurred: {error}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Upload files to Google Drive using Python."
    )
    parser.add_argument(
        "file_path", 
        help="Path to the local file to upload."
    )
    parser.add_argument(
        "--name", "-n", 
        help="Name for the uploaded file on Google Drive (default: same as local file)."
    )
    parser.add_argument(
        "--folder", "-f", 
        help="Google Drive Folder ID where the file should be placed."
    )
    parser.add_argument(
        "--mimetype", "-m", 
        help="Explicit MIME type for the file (default: auto-detected)."
    )
    parser.add_argument(
        "--credentials", "-c", 
        default="credentials.json",
        help="Path to credentials.json file (default: credentials.json)."
    )
    parser.add_argument(
        "--token", "-t", 
        default="token.json",
        help="Path to save/load authentication token (default: token.json)."
    )

    args = parser.parse_args()

    upload_file(
        file_path=args.file_path,
        drive_filename=args.name,
        folder_id=args.folder,
        credentials_path=args.credentials,
        token_path=args.token,
        mimetype=args.mimetype
    )


if __name__ == "__main__":
    main()
