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

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        echo "$DOCKERHUB_TOKEN" | docker login \
                            -u "$DOCKERHUB_USERNAME" \
                            --password-stdin

                        docker tag flask-blog:${BUILD_NUMBER} \
                            kowsie/flask-blog:${BUILD_NUMBER}

                        docker tag flask-blog:${BUILD_NUMBER} \
                            kowsie/flask-blog:latest

                        docker push kowsie/flask-blog:${BUILD_NUMBER}
                        docker push kowsie/flask-blog:latest
                    '''
                }
            }
        }
        stage('Deploy to Application Server') {
            steps {
                sshagent(credentials: ['app-server-ssh']) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ec2-user@172.31.5.195 '
                            set -e
                            docker pull kowsie/flask-blog:${BUILD_NUMBER}
                            docker stop flask-blog || true
                            docker rm flask-blog || true
                            docker run -d \
                                --name flask-blog \
                                -p 5000:5000 \
                                -v /home/ec2-user/blog-data:/data \
                                --restart unless-stopped \
                                kowsie/flask-blog:${BUILD_NUMBER}
                        '
                    """
                }
            }
        }
    }
}
