# Diabetes Prediction System 🚀

This is an end-to-end Machine Learning project to predict whether a patient is diabetic based on medical features. This project includes data preprocessing, model training, a Flask API, and a beautiful web interface. It is fully containerized using Docker and is ready for cloud deployment.

## 📁 Repository Structure

```
├── app.py                # Flask Web API and server
├── diabetes.csv          # Pima Indians Diabetes Dataset
├── Dockerfile            # Docker configuration for containerization
├── download_data.py      # Script to download and format the dataset
├── index.html            # Beautiful, responsive frontend interface
├── model.pkl             # Trained Random Forest Model
├── README.md             # Project documentation (this file)
├── Report.md             # Detailed Technical Report
├── requirements.txt      # Python dependencies
├── scaler.pkl            # StandardScaler object for data normalization
└── train.py              # Script to preprocess data and train the model
```

## 🚀 How to Run Locally

### Prerequisites
Make sure you have Python 3.10+ installed.

### 1. Clone & Setup
```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Data and Train Model
```bash
# Download the dataset
python download_data.py

# Train the model (This generates model.pkl and scaler.pkl)
python train.py
```

### 3. Run the Flask Server
```bash
python app.py
```

### 4. Test the App
Open your browser and navigate to `http://localhost:10000` to interact with the web interface.

---

## 🐳 Docker Setup

To build and run the application using Docker:

```bash
# Build the Docker image
docker build -t diabetes-prediction-app .

# Run the Docker container
docker run -p 10000:10000 diabetes-prediction-app
```
The app will be accessible at `http://localhost:10000`.

---

## ☁️ Cloud Deployment (Render)

1. Push this repository to GitHub.
2. Log in to [Render](https://render.com) and click **New > Web Service**.
3. Connect your GitHub repository.
4. Set the following configuration:
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --bind 0.0.0.0:$PORT app:app` (Render automatically provides the `$PORT` environment variable).
5. Click **Create Web Service**.

Once deployed, Render will provide a live URL (e.g., `https://your-app.onrender.com`).

---

## 🔗 API Usage

You can also interact with the API programmatically.

**Endpoint**: `/predict`
**Method**: `POST`
**Body (JSON)**:
```json
{
  "features": [2, 120, 70, 20, 85, 30.5, 0.5, 40]
}
```

**Response**:
```json
{
  "prediction": 0,
  "result": "Not Diabetic"
}
```
