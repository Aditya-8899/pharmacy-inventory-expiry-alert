# 💊 Pharmacy Inventory & Expiry Alert System

![Project](https://img.shields.io/badge/Project-Pharmacy%20Inventory-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![CI/CD](https://img.shields.io/badge/Pipeline-Jenkins-red)
![Status](https://img.shields.io/badge/Status-Development-orange)

## 📌 Project Overview

The **Pharmacy Inventory & Expiry Alert System** is a software project designed to help pharmacies manage medicine inventory and monitor medicine expiry dates.

The main purpose of this project is to simplify medicine stock management, reduce the risk of expired medicines being used or sold, and help pharmacy staff maintain accurate inventory records.

The system aims to provide an organized way to manage medicine information, track available stock, and identify medicines approaching their expiry dates.

## 🎯 Project Objectives

- Manage pharmacy medicine inventory.
- Maintain medicine details and stock records.
- Monitor medicine manufacturing and expiry dates.
- Identify expired and soon-to-expire medicines.
- Generate alerts for low-stock medicines.
- Improve pharmacy inventory management.

## ✨ Key Features

1. **Medicine Management**
   - Add new medicines.
   - Update medicine information.
   - View medicine details.
   - Delete medicine records.

2. **Expiry Date Monitoring**
   - Track medicine expiry dates.
   - Identify expired medicines.
   - Identify medicines approaching expiry.

3. **Inventory Management**
   - Maintain stock quantities.
   - Monitor available medicines.
   - Identify low-stock medicines.

4. **Alert Management**
   - Expiry alerts.
   - Low-stock notifications.
   - Medicine stock monitoring.

*Note: Features should be marked as completed only when they are implemented in the application.*

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Docker | Containerization |
| Jenkins | CI/CD automation |
| Git | Version control |
| GitHub | Source code management |

## 🏗️ Project Architecture

```text
          Developer
              |
              v
           GitHub
              |
              v
           Jenkins
          (CI/CD)
              |
              v
           Docker
        (Container)
              |
              v
       Pharmacy App
              |
              v
       Inventory Data
              |
              v
       Expiry Monitoring
              |
              v
          Alerts
```

## 📂 Project Structure

```text
pharmacy-inventory-expiry-alert/
│
├── app/
│   └── Application source code
│
├── docker/
│   └── Docker configuration files
│
├── Jenkinsfile
│
├── README.md
│
└── .gitignore
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Aditya-8899/pharmacy-inventory-expiry-alert.git
```

### Step 2: Navigate to Project

```bash
cd pharmacy-inventory-expiry-alert
```

### Step 3: Check Python Version

```bash
python3 --version
```

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

**Mac/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

If your project contains `requirements.txt`:

```bash
pip install -r requirements.txt
```

### Step 6: Run Application

Check the application entry-point file inside the `app/` directory and run the appropriate command.

For example:

```bash
python3 app/main.py
```

*The entry-point command may need adjustment according to your actual application files.*

## 🐳 Docker Setup

Build Docker image:

```bash
docker build -t pharmacy-inventory .
```

Run Docker container:

```bash
docker run -d -p 5000:5000 --name pharmacy-app pharmacy-inventory
```

Check running containers:

```bash
docker ps
```

*Adjust the Dockerfile location and application port according to your configuration.*

## 🔄 CI/CD Pipeline

This repository includes a `Jenkinsfile` for Jenkins pipeline configuration.

A CI/CD workflow can include:

1. Source code checkout from GitHub.
2. Application build.
3. Dependency installation.
4. Application testing.
5. Docker image creation.
6. Deployment.

The actual stages depend on the current Jenkinsfile configuration.

## 📸 Project Screenshots

Add your actual application screenshots in the `screenshots/` directory.

### 1. Application Dashboard

![Dashboard](screenshots/dashboard.png)

### 2. Medicine Inventory

![Medicine Inventory](screenshots/medicine-inventory.png)

### 3. Expiry Alert Dashboard

![Expiry Alerts](screenshots/expiry-alerts.png)

### 4. Docker Containers

![Docker](screenshots/docker-containers.png)

### 5. Jenkins Pipeline

![Jenkins](screenshots/jenkins-pipeline.png)

## 🔮 Future Enhancements

- Email and SMS expiry notifications.
- Barcode scanning for medicines.
- Advanced inventory reports.
- Cloud deployment using AWS.
- Automated CI/CD deployment.
- Role-based user authentication.

## 👨‍💻 Developer

**Aditya Jadhav**

- GitHub: [Aditya-8899](https://github.com/Aditya-8899)
- Project: Pharmacy Inventory & Expiry Alert System

## 📜 License

This project is intended for educational and learning purposes. Add a suitable open-source license if you wish to distribute it under specific reuse terms.

---

⭐ If you find this project useful, consider giving the repository a star!
