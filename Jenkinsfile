pipeline {

    agent any

    stages {

        stage('Build') {
            steps {
                echo 'Building Application'
                bat 'docker build -t evaluation-plan .'
            }
        }

        stage('Test') {
            steps {
                echo 'Running Tests'
                bat 'docker run --rm evaluation-plan python -m py_compile app.py'
            }
        }

        stage('Release') {
            steps {
                echo 'Release Ready'
            }
        }

        stage('Deploy') {
            steps {
                bat '''
                docker rm -f evaluation-plan-container || exit 0
                docker run -d -p 5000:5000 --name evaluation-plan-container evaluation-plan
                '''
            }
        }
    }
}