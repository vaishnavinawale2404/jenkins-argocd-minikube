
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'vaishnavinawale2404/flask-app'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code downloaded from GitHub'
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    python3 -m compileall -q app.py
                    echo "Application syntax test passed"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ${DOCKER_IMAGE}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DH_USER',
                        passwordVariable: 'DH_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        echo "$DH_TOKEN" | docker login \
                          -u "$DH_USER" --password-stdin

                        docker push ${DOCKER_IMAGE}:${BUILD_NUMBER}

                        docker logout
                    '''
                }
            }
        }

        stage('Update Kubernetes Manifest') {
            steps {
                sh '''
                    sed -i "s|image: .*|image: ${DOCKER_IMAGE}:${BUILD_NUMBER}|" \
                    k8s/deployment.yaml

                    git config user.name "Jenkins"
                    git config user.email "jenkins@example.local"

                    git add k8s/deployment.yaml
                    git commit -m "Update Flask image to ${BUILD_NUMBER}"
                '''
            }
        }

        stage('Push Manifest to GitHub') {
            steps {
                withCredentials([
                    gitUsernamePassword(
                        credentialsId: 'github-pat',
                        gitToolName: 'Default'
                    )
                ]) {
                    sh 'git push origin HEAD:main'
                }
            }
        }
    }

    post {
        success {
            echo 'CI successful! Image pushed and GitOps manifest updated.'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
