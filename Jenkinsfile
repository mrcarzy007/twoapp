pipeline {
    agent any 
           environment {
        DOCKER_HUB_USER = "devopsaditya123"
        IMAGE_NAME = "${DOCKER_HUB_USER}/twoapp"
        IMAGE_TAG = "v1"
    }
    stages {
        stage("1. Git Checkout") {
            steps {
                git branch: 'main', 
                    url: 'https://github.com/mrcarzy007/twoapp.git'
            }
        }
        
        stage("2. Docker Build") {
            steps {
                echo "Docker Build Image"
                sh "docker build -t devopsaditya123/twoapp:v1 ."
            }
        }
        
        stage("3. Push to Docker Hub") {
            steps {
                withCredentials([usernamePassword(credentialsId: 'docker-hub-pass', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh 'echo $PASS | docker login -u $USER --password-stdin'
                    sh "docker push devopsaditya123/twoapp:v1"
                }
            }
        }
    }
}