# Insurance Premium Category Predictor

An end-to-end machine learning application that predicts a customer's insurance premium category (**Low / Medium / High**) using a Random Forest classifier. The model is served through a **FastAPI** REST API, containerized with **Docker** and deployed on **AWS EC2**. A **Streamlit** frontend is included for interactive predictions.

**Live API Docs:** http://3.110.117.170:8000/docs

## Features

- Feature engineering: BMI, age group, lifestyle risk and city tier
- Random Forest classifier in a Scikit-learn Pipeline with One-Hot Encoding
- FastAPI REST API with Pydantic validation and input normalization
- Returns the predicted class, confidence score and per-class probabilities
- Health-check endpoint for monitoring
- Streamlit frontend for interactive predictions
- Dockerized and deployed on AWS EC2

## Tech Stack

Python, FastAPI, Scikit-learn, Pandas, Pydantic, Streamlit, Docker, AWS EC2

## Project Structure

```
Insurance-Premium-Prediction/
├── app.py                  # FastAPI application
├── frontend.py             # Streamlit frontend
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
├── README.md
├── schema/
│   ├── __init__.py
│   ├── user_input.py       # Pydantic input model + feature engineering
│   └── prediction_response.py
├── model/
│   ├── __init__.py
│   ├── predict.py          # Model loading and prediction logic
│   └── model.pkl           # Trained Scikit-learn pipeline
├── data/
│   └── india_dataset_500_with_insurance_premium.csv
└── notebooks/
    └── fastapi-ml-model.ipynb   # Training notebook
```

## API Endpoints

| Method | Endpoint   | Description                          |
|--------|------------|--------------------------------------|
| GET    | `/`        | Welcome message                      |
| GET    | `/health`  | Health check and model-loaded status |
| POST   | `/predict` | Predict the premium category         |

Interactive Swagger documentation is available at `/docs`.

## Run Locally (without Docker)

```bash
git clone https://github.com/Pavanaj20/Insurance-Premium-Prediction.git
cd Insurance-Premium-Prediction
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app:app --reload
```

In a second terminal, start the Streamlit frontend:

```bash
streamlit run frontend.py
```

- API docs: [http://localhost:8000/docs](http://3.110.117.170:8000/docs)
- Streamlit app: http://localhost:8501

## Run with Docker

### Prerequisites

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows/Mac) or Docker Engine (Linux), and check it works:

```bash
docker --version
```

### 1. Dockerfile

The project uses this `Dockerfile` in the root folder:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 2. Build the image

```bash
docker build -t insurance-predictor .
```

### 3. Run the container

```bash
docker run -d -p 8000:8000 --name insurance-api insurance-predictor
```

- `-d` runs the container in the background
- `-p 8000:8000` maps port 8000 of your machine to port 8000 of the container
- `--name` gives the container a readable name

Open [http://localhost:8000/docs](http://3.110.117.170:8000/docs) to test the API.

### 4. Useful Docker commands

```bash
docker ps                      # list running containers
docker logs insurance-api      # view the API logs
docker stop insurance-api      # stop the container
docker start insurance-api     # start it again
docker rm insurance-api        # remove the container
docker images                  # list images
```

### 5. Run the Streamlit frontend against the container

With the API container running, start the frontend from your machine:

```bash
streamlit run frontend.py
```

By default `frontend.py` calls `http://localhost:8000/predict`. To use the deployed API instead, change `API_URL` in `frontend.py` to `http://3.110.117.170:8000/predict`.

### 6. Pull the image from Docker Hub (optional)

If the image is published on Docker Hub, anyone can run it without building:

```bash
docker pull docurd20/insurance-premium-api:latest
docker run -d -p 8000:8000 docurd20/insurance-premium-api:latest
```

To publish your own image:

```bash
docker login
docker tag insurance-predictor docurd20/insurance-premium-api:latest
docker push docurd20/insurance-premium-api:latest
```

## Deployment on AWS EC2

The Docker image was deployed on an AWS EC2 instance. The general steps:

1. Launch an EC2 instance (for example Ubuntu on a t2.micro) and connect to it over SSH.
2. Install Docker on the instance:
   ```bash
   sudo apt update
   sudo apt install -y docker.io
   sudo systemctl enable --now docker
   sudo usermod -aG docker $USER
   ```
   Log out and back in so the group change takes effect.
3. Get the image onto the instance, either by pulling it from Docker Hub:
   ```bash
   docker pull docurd20/insurance-premium-api:latest
   ```
   or by cloning this repository and building it there:
   ```bash
   git clone https://github.com/Pavanaj20/Insurance-Premium-Prediction.git
   cd Insurance-Premium-Prediction
   docker build -t insurance-predictor .
   ```
4. Run the container so it restarts automatically after a reboot:
   ```bash
   docker run -d --restart unless-stopped -p 8000:8000 --name insurance-api insurance-predictor
   ```
5. In the EC2 **Security Group**, add an inbound rule allowing **TCP port 8000**.
6. Open `http://3.110.117.170:8000/docs` in your browser.

**Notes**

- The public IP of an EC2 instance changes when it is stopped and started, unless an Elastic IP is attached.
- Stop the instance when not in use to avoid charges.

## Sample Request

`POST /predict`

```json
{
  "Age": 35,
  "Height": 170,
  "Weight": 70,
  "Income_LPA": 12,
  "Smoker": "Yes",
  "City": "Mumbai",
  "Occupation": "Software Engineer"
}
```

### Sample curl command

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"Age": 35, "Height": 170, "Weight": 70, "Income_LPA": 12, "Smoker": "Yes", "City": "Mumbai", "Occupation": "Software Engineer"}'
```

## Sample Response

```json
{
  "predicted_category": "Medium",
  "confidence": 0.74,
  "class_probabilities": {
    "High": 0.01,
    "Low": 0.25,
    "Medium": 0.74
  }
}
```

> Replace this with real output from your `/docs` page.

## Model Details

- **Algorithm:** Random Forest Classifier (Scikit-learn Pipeline)
- **Dataset:** 500 records of Indian customers (age, height, weight, income, smoker status, city, occupation)
- **Engineered features:** BMI, age group, lifestyle risk, city tier
- **Preprocessing:** One-Hot Encoding for categorical features
- **Evaluation:** 80/20 train-test split, high accuracy on the held-out test set

## Screenshots

### Streamlit App
![Streamlit App](screenshots/streamlit-app1.png)
![Streamlit App](screenshots/streamlit-app2.png)

### API Docs
![API Docs](screenshots/api-docs1.png)
![API Docs](screenshots/api-docs2.png)

## Future Improvements

- Cross-validation and hyperparameter tuning
- Validation on larger, real-world data
- HTTPS with a load balancer or Nginx reverse proxy
- CI/CD pipeline for automatic deployment

## Author

**Pavanaj** — [GitHub](https://github.com/Pavanaj20) | [LinkedIn](www.linkedin.com/in/pavanaj-inamdar-524564321)
