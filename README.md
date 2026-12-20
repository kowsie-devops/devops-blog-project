# End-to-End DevOps CI/CD Pipeline – Flask Blog Application

An end-to-end DevOps project demonstrating automated application deployment, containerization, CI/CD automation, and infrastructure monitoring using AWS, Jenkins, Docker, Prometheus, and Grafana.

## Project Overview

This project automates the deployment of a Python Flask Blog Application using a Jenkins CI/CD pipeline.

Whenever code is pushed to GitHub, a webhook automatically triggers Jenkins. Jenkins checks out the source code, builds a Docker image, pushes it to Docker Hub, and deploys the updated application to an AWS EC2 instance.

Prometheus and Grafana provide infrastructure monitoring and visualization of server metrics.

## Architecture

**Deployment workflow:**

Developer → GitHub → GitHub Webhook → Jenkins → Docker Build → Docker Hub → AWS Application EC2

**Monitoring workflow:**

AWS EC2 Servers → Node Exporter → Prometheus → Grafana Dashboard

![DevOps Project Architecture](./screenshots/devops-architecture.png)

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Python, Flask, SQLite |
| Version Control | Git, GitHub |
| CI/CD | Jenkins, Jenkins Pipeline |
| Containerization | Docker, Docker Hub |
| Cloud Infrastructure | AWS EC2 |
| Monitoring | Prometheus, Node Exporter, Grafana |
| Automation | Jenkinsfile, Bash, SSH |
| Operating System | Amazon Linux 2023 |

## AWS Infrastructure

The project uses three EC2 instances:

| Server | Purpose |
|---|---|
| Jenkins Server | CI/CD pipeline execution and Docker image build |
| Application Server | Hosts the Flask application in a Docker container |
| Monitoring Server | Runs Prometheus and Grafana |

Private IP communication is used for server-to-server operations where configured.

## CI/CD Pipeline Workflow

The Jenkins pipeline consists of four stages:

1. **Checkout**
   - Retrieves the latest application source code from GitHub.

2. **Build Docker Image**
   - Builds a Docker image using the project Dockerfile.
   - Tags the image using the Jenkins build number.

3. **Push to Docker Hub**
   - Authenticates using Jenkins credentials.
   - Pushes the versioned image and `latest` tag to Docker Hub.

4. **Deploy to AWS EC2**
   - Connects to the application server using SSH.
   - Pulls the latest versioned Docker image.
   - Stops and removes the previous application container.
   - Starts the updated container.

GitHub webhooks automatically trigger the pipeline whenever changes are pushed to the configured branch.

## Application Deployment

The Flask application runs inside a Docker container.

- Application port: `5000`
- Container name: `flask-blog`
- Docker image: `kowsie/flask-blog`
- Database: SQLite
- Persistent database directory: `/home/ec2-user/blog-data`

A host directory is mounted into the container at `/data` to preserve SQLite database files across container replacements.

## Local Gunicorn Enhancement (Local Testing)

As a subsequent improvement, Gunicorn was integrated as the WSGI application server for the Flask application and tested locally using Docker.

### Implementation

- Added Gunicorn 23.0.0 to application dependencies.
- Updated the Dockerfile to start the Flask application using Gunicorn.
- Configured Gunicorn to listen on port `5000`.
- Used Docker port mapping `5001:5000` for local testing.
- Mounted the host `data/` directory to `/data` inside the container to persist SQLite database files.

### Local Testing

Docker image: `flask-blog-gunicorn:v1`

Container name: `flask-blog-gunicorn`

Local application URL: `http://localhost:5001`

Verified:
- Gunicorn starts successfully inside the Docker container.
- Flask application loads through Gunicorn.
- New blog posts can be published.
- Existing posts remain available after refreshing the browser.
- SQLite data is stored using a persistent Docker volume.

**Note:** This Gunicorn enhancement was tested locally. The previously documented AWS EC2 deployment remains unchanged and used the earlier Flask startup configuration.

## Monitoring and Observability

Prometheus collects infrastructure metrics from the configured monitoring targets.

Node Exporter exposes Linux system metrics, including:

- CPU utilization
- Memory utilization
- Disk utilization
- Network traffic

Grafana connects to Prometheus as its data source and visualizes the collected metrics.

### Grafana Dashboard Panels

The dashboard includes:

1. CPU Usage (%)
2. Memory Usage (%)
3. Disk Usage (%)
4. Network Receive Traffic
5. Network Transmit Traffic
6. Server Availability

Prometheus target availability is also verified using the `up` metric.

## Repository Structure

```text
devops-blog-project/
│
├── app/
│   ├── app.py
│   ├── requirements.txt
│   ├── static/
│   └── templates/
│
├── tests/
│   └── test_app.py
│
├── scripts/
│   ├── backup_db.sh
│   └── deploy.sh
│
├── screenshots/
│   ├── devops-architecture.png
│   ├── flask-app-running.png
│   ├── jenkins-pipeline-success.png
│   ├── dockerhub-images.png
│   ├── prometheus-targets-up.png
│   └── grafana-monitoring-dashboard.png
│
├── requirements-dev.txt
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── README.md
└── .gitignore
```
## Automated Testing

Pytest is used to perform automated testing of the Flask application.

### Test Coverage

- Home page endpoint validation.
- Blog post creation using an automated HTTP POST request.
- HTTP response status verification.
- Verification that the newly created post appears in the response.

### Development Dependencies

Testing dependencies are maintained separately in `requirements-dev.txt`.

```bash
pip install -r requirements-dev.txt
```

### Run Automated Tests

```bash
pytest -v
```

**Latest test result:** 2 tests passed successfully.

The automated POST request created a test blog post, which was also verified through the browser.

## Important Verification Commands

### Python Automated Tests

```bash
pip install -r requirements-dev.txt
pytest -v
```

### Docker

```bash
docker --version
docker ps
docker images
docker logs flask-blog
```

### Jenkins

```bash
sudo systemctl status jenkins
```

### Prometheus

```bash
sudo systemctl status prometheus
```

Open the Prometheus targets page:

```text
http://<MONITORING_SERVER_PUBLIC_IP>:9090/targets
```

### Node Exporter

```bash
sudo systemctl status node_exporter
```

### Grafana

```bash
sudo systemctl status grafana-server
```

Open Grafana:

```text
http://<MONITORING_SERVER_PUBLIC_IP>:3000
```

## Key DevOps Concepts Demonstrated

- Git-based version control
- Automated CI/CD using Jenkins
- GitHub webhook integration
- Docker image creation and versioning
- Docker Hub image management
- Automated deployment to AWS EC2
- SSH-based server communication
- Persistent application data using Docker volumes
- Infrastructure monitoring using Prometheus
- Metrics visualization using Grafana
- Linux system administration and service management

## Project Outcome

Successfully implemented and tested an end-to-end CI/CD workflow.

A GitHub code push automatically triggers Jenkins, builds and publishes a Docker image, and deploys the application to AWS EC2.

Prometheus and Grafana provide visibility into the infrastructure's resource utilization and server availability.

## Author

**Kowsalya Ganesan**

GitHub: https://github.com/kowsie-devops

Project Repository: https://github.com/kowsie-devops/devops-blog-project

## Project Screenshots

### 1. Application Running on AWS EC2
![Flask Application](screenshots/flask-app-running.png)

### 2. Jenkins CI/CD Pipeline
![Jenkins Pipeline](screenshots/jenkins-pipeline-success.png)

### 3. Docker Hub Images
![Docker Hub](screenshots/dockerhub-images.png)

### 4. Prometheus Targets
![Prometheus Targets](screenshots/prometheus-targets-up.png)

### 5. Grafana Monitoring Dashboard
![Grafana Dashboard](screenshots/grafana-monitoring-dashboard.png)
