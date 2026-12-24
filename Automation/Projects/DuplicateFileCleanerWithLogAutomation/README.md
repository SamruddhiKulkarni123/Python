# Duplicate File Cleaner with Log Automation

A Python automation script that periodically finds and deletes duplicate files from a directory, records the operation in a log file and emails the log for audit.

## Features

- Duplicate detection using MD5 checksum (compares content, not file names)
- Scans the given folder and all its subfolders
- Keeps one copy of each file and deletes the rest
- Creates a timestamped log file for every run
- Sends the log file by email
- Runs every minute using the `schedule` library

## Tech Stack

Python, `os`, `hashlib`, `schedule`, `smtplib`

## Requirements

- Python 3
- A Gmail account with 2-Step Verification and an App Password

Install the required library:

```
pip install schedule
```

## Setup

In the `SendMail()` function of `DuplicateFileCleanerFinal.py`, replace the dummy values:

```python
sender_email = "youremail@gmail.com"
app_password = "yourpassword"
receiver_email = "receiveremail@gmail.com"
```

Use a Gmail App Password, not your normal password. Never commit your real password.

## Usage

```
python DuplicateFileCleanerFinal.py <DirectoryName>
```

Example:

```
python DuplicateFileCleanerFinal.py Four
```

The first cleanup runs one minute after the script starts. Press `Ctrl+C` to stop it.

## How It Works

1. Calculates the MD5 checksum of every file.
2. Groups files that have the same checksum.
3. Deletes every file in a group except the first one found.
4. Writes the deleted file names and total count to a log file.
5. Emails the log file to the receiver.

## Warning

Deleted files are removed permanently and do not go to the Recycle Bin. Test on a sample folder first.
