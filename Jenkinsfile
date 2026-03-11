pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                script {
                    sh 'docker build -t lab-container-ci-cd .'
                }
            }
        }
        stage('Test') {
            steps {
                echo 'No tests defined'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploy stage - custom script'
            }
        }
    }
}
