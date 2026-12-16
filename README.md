# Phone Share

A simple local web app for transferring files from an Android phone to a Linux laptop over Wi-Fi. Open a page in the phone's browser, upload files, and download them on the laptop.

## Features

- Upload one or more files from any device on the same network
- View and download all uploaded files from a web page
- Filenames are sanitised automatically to prevent unsafe paths
- Uploads are capped at 2 GB per request (configurable)

## Requirements

- Linux (tested on Debian/Ubuntu-based systems)
- Python 3.8 or newer
- An Android phone and the laptop on the **same Wi-Fi network**

## Installation

1. Install Python's virtual environment support (Debian/Ubuntu):

   sudo apt install python3-venv
 

2. Clone the repository:

   git clone https://github.com/mathurjayesh2007-stack/phone-share.git
   cd phone-share

3. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate
  

4. Install the dependencies:
   pip install -r requirements.txt
   ```

## Usage

### Start the server
```bash
python3 -m venv venv
source venv/bin/permissions 
```
With the virtual environment active, run:

```bash
python app.py
```

The server listens on port 5000 on all network interfaces.

### Find the laptop's IP address

```bash
hostname -I
```

Use the first address listed, for example `192.168.1.42`.

### Connect from Android

1. Make sure the phone is on the same Wi-Fi network as the laptop.
2. Open a browser on the phone and go to `http://192.168.1.42:5000` (replace with your IP).
3. Tap **Upload**, choose files, and submit. They appear in the list on the page.

### Download files on the laptop

Uploaded files are saved in `~/phone_uploads`. You can also download them through the web page at `http://localhost:5000`.

### Stop the server

Press **Ctrl+C** in the terminal where the server is running.

If the terminal was closed, find the process and stop it:


pgrep -af app.py
kill <PID>


Replace `<PID>` with the number shown. If the process does not stop, use `kill -9 <PID>`.

## Configuration

| Setting | Location in `app.py` | Default | Description |
|---|---|---|---|
| Upload folder | `UPLOAD_FOLDER` | `~/phone_uploads` | Where uploaded files are saved |
| Max upload size | `MAX_CONTENT_LENGTH` | 2 GB | Maximum size of a single upload request |
| Port | `app.run(port=...)` | `5000` | Port the server listens on |

## Firewall

If the phone cannot connect, allow the port through the firewall. With `ufw`:

sudo ufw allow 5000/tcp


## Security Warning

This app has no authentication and no encryption. Anyone on the same network who knows the address can upload and download files. Traffic is sent over plain HTTP.

- Only run it on trusted networks.
- Do not expose it to the internet or use it on public Wi-Fi.
- Stop the server when you are not using it.

## Troubleshooting

| Problem | Solution |
|---|---|
| Phone cannot load the page | Confirm both devices are on the same Wi-Fi, check the IP address, and open the port in the firewall |
| `ModuleNotFoundError: No module named 'flask'` | Activate the virtual environment (`source venv/bin/activate`) and run `pip install -r requirements.txt` |
| Address already in use | Another process is using port 5000. Stop it with `pgrep -af app.py` and `kill <PID>` |
| Uploaded file has a different name | Filenames are sanitised, so spaces become underscores and special characters are removed |
| Same-named upload overwrote an old file | The app does not rename duplicates. Rename the file before uploading |

## Project Structure

```text
phone-share/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```


