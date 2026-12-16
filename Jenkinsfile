pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t flask-blog:${BUILD_NUMBER} .'
                echo 'Docker image built successfully'
            }
        }
    }
}
