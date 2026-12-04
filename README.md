# 🚀 Flask Application – CI/CD Automation Using Jenkins on AWS EC2

### ☁️ Cloud & DevOps Project

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white](https://img.shields.io/badge/Flask-000000?style=for-the-badge\&logo=flask\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/AWS_EC2-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white](https://img.shields.io/badge/AWS_EC2-FF9900?style=for-the-badge\&logo=amazonaws\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge\&logo=jenkins\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge\&logo=docker\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" />
\</p>

---

## 🌟 Project Overview

This project demonstrates the development of a Python Flask web application and the integration of DevOps tools to establish a CI/CD workflow.

The application source code is maintained in GitHub, while Jenkins is configured on an AWS EC2 Linux instance to retrieve the latest code and automate the build process.

Docker is used to prepare the application for containerization, and Pytest is used to create test cases for validating application functionality.

The project helped me understand how application development, version control, cloud infrastructure and automation tools work together in a software delivery workflow.

## 🎯 Project Objectives

- Develop a simple web application using Python Flask.
- Manage source code using Git and GitHub.
- Set up Jenkins on AWS EC2.
- Integrate Jenkins with a GitHub repository.
- Configure Poll SCM for automatic source code checking.
- Explore automated application testing using Pytest.
- Create a Dockerfile for application containerization.

## 🛠️ Technologies & Tools

| Technology   | Purpose                      |
| :----------- | :--------------------------- |
| 🐍 Python    | Application development      |
| Flask        | Web application framework    |
| Git          | Version control              |
| GitHub       | Source code management       |
| Jenkins      | CI/CD automation             |
| AWS EC2      | Cloud infrastructure         |
| Amazon Linux | Server operating system      |
| Docker       | Application containerization |
| Pytest       | Automated testing            |

## 🏗️ Project Architecture

The following diagram represents the workflow implemented in this project.

```text
          👩‍💻 Developer
                |
                ▼
          Python Flask App
                |
                ▼
             Git
                |
                ▼
             GitHub
                |
          Poll SCM Check
                |
                ▼
        Jenkins on AWS EC2
                |
                ▼
         Source Code Checkout
                |
                ▼
         Build / Test Stage
                |
                ▼
          Dockerfile
                |
                ▼
       Containerized Application
```

## ⚙️ Project Implementation

### 1. 🐍 Flask Application Development

Developed a basic web application using Python and Flask.

**Activities:**

- Created the Flask application.
- Implemented a Python function to return an HTML response.
- Organized the application files.
- Prepared the application for version control and containerization.

### 2. 🔗 Git & GitHub Integration

Used Git and GitHub to manage and maintain application source code.

**Activities:**

- Created a GitHub repository.
- Connected the local project to the remote repository.
- Tracked application changes using Git.
- Committed and pushed updated code to the main branch.

**Commands used:**

```bash
git add .
git commit -m "Update application code"
git push origin main
git status
git log --oneline
```

### 3. ☁️ AWS EC2 Infrastructure Setup

Used Amazon EC2 to provision a Linux-based cloud server for hosting Jenkins.

**Activities:**

- Launched an EC2 Linux instance.
- Connected to the instance using SSH through MobaXterm.
- Installed and configured Jenkins.
- Managed Jenkins using Linux systemd commands.
- Accessed the Jenkins dashboard through a web browser.

**Linux commands:**

```bash
sudo systemctl start jenkins
sudo systemctl status jenkins
sudo systemctl restart jenkins
sudo systemctl enable jenkins
```

### 4. 🔄 Jenkins & GitHub Integration

Configured a Jenkins Freestyle project named `Flask-App`.

**Activities:**

- Connected Jenkins to the GitHub repository.
- Configured the repository URL.
- Selected the `main` branch.
- Configured Poll SCM to periodically check for source code changes.
- Triggered Jenkins builds and monitored execution through Console Output.

**Poll SCM Schedule:**

```text
H/5 * * * *
```

This checks the GitHub repository approximately every five minutes and triggers a build when Jenkins detects new changes.

### 5. 🐳 Docker Containerization

Created a Dockerfile to define the environment and instructions required to package the Flask application into a Docker image.

**Activities:**

- Created a Dockerfile.
- Defined application dependencies and configuration.
- Explored Docker image creation and container execution.

**Docker commands:**

```bash
docker build -t flask-app .
docker images
docker run -d -p 5000:5000 flask-app
docker ps
```

### 6. 🧪 Automated Testing Using Pytest

Created a Pytest test case to validate the output of a function in the Flask application.

**Example test case:**

```python
from app import sktechopsmobilenumber

def test_sktechopsmobilenumber():
    assert sktechopsmobilenumber() == '<h1 style="color:red;">FOR TRAINING ENQUIRY: +91 9688023053</h1>'
```

**Test execution command:**

```bash
pytest -v
```

## 📁 Project Structure

```text
Flask-App/
│
├── app.py
├── test_app.py
├── Dockerfile
├── README.md
│
└── screenshots/
    ├── github-repository.png
    ├── jenkins-dashboard.png
    ├── jenkins-build.png
    ├── aws-ec2.png
    └── docker.png
```

## 📸 Project Screenshots

Add screenshots of your actual implementation below.

| Component         | Screenshot                                               |
| :---------------- | :------------------------------------------------------- |
| GitHub Repository | Add `github-repository.png`                              |
| Jenkins Dashboard | Add `jenkins-dashboard.png`                              |
| Jenkins Build     | Add `jenkins-build.png`                                  |
| AWS EC2 Instance  | Add `aws-ec2.png`                                        |
| Docker            | Add `docker.png`                                         |
| Pytest            | Add `pytest-success.png` after successful test execution |

## 📚 Key Learnings

Through this hands-on project, I gained exposure to:

- Python Flask application development.
- Git and GitHub version control.
- AWS EC2 instance provisioning and management.
- Jenkins installation and configuration.
- GitHub integration with Jenkins.
- Poll SCM configuration.
- Dockerfile creation and containerization concepts.
- Pytest test case creation and execution.
- Linux commands and service management.
- Understanding the CI/CD workflow.

## 🎓 Conclusion

This project provided an opportunity to work with different technologies involved in the Cloud and DevOps ecosystem.

By integrating Flask, GitHub, Jenkins, AWS EC2, Docker and Pytest, I gained a better understanding of how application source code can be managed, retrieved, tested and prepared for deployment.

It was a valuable hands-on experience in understanding CI/CD automation and cloud-based application workflows.

---

## 👩‍💻 Author

**Shreevarsha Gopal**

Cloud & DevOps Enthusiast



---

\<p align="center">   ⭐ \<b>Thank you for visiting my project!\</b>   \<br/>   \<i>Learning by building, experimenting and improving.\</i> \</p>
