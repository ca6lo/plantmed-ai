# 🌿 Medicinal Plant Identification System using API

A simple Streamlit web application that allows users to upload an image of a plant leaf, identifies the plant using the **PlantNet API**, and retrieves its information and medicinal uses from the **Wikipedia API**.

## Features
- **Plant Identification:** Uses the free PlantNet API to recognize plants from uploaded images (JPG, JPEG, PNG).
- **Wikipedia Integration:** Automatically fetches a summary and medicinal uses (if any) using the Wikipedia API based on the identified scientific name.
- **Confidence Score:** Displays the AI's confidence level for the prediction.
- **Simple UI:** Built with Streamlit for a clean, college-friendly user experience.
- **Error Handling:** Gracefully handles invalid API keys, connection errors, and plants that cannot be identified.

---

## 🚀 Setup & Installation

### Prerequisites

1. **Python 3.8+** installed on your system.
2. **PlantNet API Key**: You need a free API key from PlantNet.
   - Go to [my.plantnet.org](https://my.plantnet.org/)
   - Create an account and generate a new API key.
   - Open `app.py` in your code editor and replace `"YOUR_PLANTNET_API_KEY"` (around line 7) with your actual API key.

### Local Installation

1. **Open the terminal / command prompt** in this project folder.
2. **Install the required libraries**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App Locally

1. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
2. The app will automatically open in your default web browser (usually at `http://localhost:8501`).

---

## 🌐 Deployment Instructions 

### Option 1: Streamlit Community Cloud (Recommended & Easiest)
1. Upload your project files (`app.py`, `requirements.txt`, and `README.md`) to a **public GitHub Repository**.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and log in/create a free account.
3. Click on **New app**.
4. Connect your GitHub account and select the repository containing this project.
5. Set the **Main file path** to `app.py`.
6. Click **Deploy**. Your app will be live and accessible publicly in a few minutes!

*(Optional Security best practice: Do not upload your API key straight to GitHub. Leave it as "YOUR_PLANTNET_API_KEY" in the file, go to your Streamlit App settings -> Secrets, and add `PLANTNET_API_KEY = "your_key"`. Update `app.py` to use `st.secrets["PLANTNET_API_KEY"]` if you use this method).*

### Option 2: Render
1. Upload your project to a **GitHub Repository**.
2. Go to [Render.com](https://render.com/) and create a free account.
3. Click on **New +** and select **Web Service**.
4. Connect your GitHub and select the repository.
5. Fill in the details:
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT`
6. Click **Create Web Service**. 
   *(Note: Free instances on Render might take about 1 minute to "wake up" after a period of inactivity).*

---

## 🛠 Technologies Used
- **Python** (Core Logic)
- **Streamlit** (Frontend framework)
- **Requests** (For REST API calls)
- **PlantNet API** (Plant Identification Engine)
- **Wikipedia API** (Information retrieval)
