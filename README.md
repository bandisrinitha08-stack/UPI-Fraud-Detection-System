# UPI Fraud Detection System

A Python-based system for detecting potential fraud in UPI transactions using QR code scanning, destination validation, and payment risk scoring.

## Overview

This project uses data analysis and a simple web interface to identify suspicious UPI payment recipients and provide a risk recommendation before payment completion.

## Project Structure

- `data/`
  - `app.py` - application entry point and web interface logic.
  - `combine.py` - dataset preparation and combination logic.
  - `eda.py` - exploratory data analysis scripts.
  - `final_dataset.csv` - final processed dataset used for risk scoring.
  - `fraud_data.csv` - sample fraud dataset.
  - `risk_summary.csv` - aggregated risk summary data.
  - `test.py` - testing and validation script.
  - `upi_data.csv` - raw UPI transaction dataset.
  - `templates/`
    - `index.html` - front-end interface for scanning QR codes and reviewing risk results.
- `data.json` - application data/configuration file.
- `history.json` - log/history file.

## Features

- Scan UPI QR codes via camera or upload an image.
- Validate UPI payment details and identify non-payment or invalid QR codes.
- Display fraud risk levels for the scanned payment recipient.
- Provide user warnings for medium and high-risk payments.
- Support for risk summary and offline datasets.

## Setup

1. Install Python 3.10+.
2. Install required packages if a `requirements.txt` file exists, or install the app dependencies manually.
3. Run the application from the project root:

```bash
python data/app.py
```

4. Open the web interface in your browser if the app starts a local server.

## How to Push to GitHub

1. Open a terminal in the project folder:
   ```bash
   cd d:/upi_fraud_project1
   ```
2. Initialize git if this project is not already a repository:
   ```bash
   "C:\Program Files\Git\cmd\git.exe" init
   ```
3. Add all project files:
   ```bash
   "C:\Program Files\Git\cmd\git.exe" add .
   ```
4. Commit the files:
   ```bash
   "C:\Program Files\Git\cmd\git.exe" commit -m "Initial commit of UPI Fraud Detection System"
   ```
5. Add the GitHub remote:
   ```bash
   "C:\Program Files\Git\cmd\git.exe" remote add origin https://github.com/bandisrinitha08-stack/UPI-Fraud-Detection-System.git
   ```
6. Rename the branch to `main` and push:
   ```bash
   "C:\Program Files\Git\cmd\git.exe" branch -M main
   "C:\Program Files\Git\cmd\git.exe" push -u origin main
   ```

## Notes

- If you do not have Git installed in PATH, these commands use the full Git executable path.
- If pushing fails due to authentication, configure GitHub credentials or use a personal access token.
- Confirm the repository exists at `https://github.com/bandisrinitha08-stack/UPI-Fraud-Detection-System`.

