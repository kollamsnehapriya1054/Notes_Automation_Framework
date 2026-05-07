pipeline {

    agent any

    stages {

        stage('Install Dependencies') {

            steps {

                bat 'pip install -r requirements.txt'
            }
        }

        stage('Start Selenium Grid') {

            steps {

                bat 'docker-compose up -d'
            }
        }

        stage('Run Parallel Tests') {

            steps {

                bat 'pytest -v -n 2'
            }
        }
    }

    post {

        always {

            archiveArtifacts artifacts: 'screenshots/*.png',
            allowEmptyArchive: true

            archiveArtifacts artifacts: 'logs/*.log',
            allowEmptyArchive: true

            bat 'docker-compose down'
        }
    }
}