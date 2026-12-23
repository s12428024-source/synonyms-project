pipeline {
    agent any

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t synonyms-app .'
            }
        }

        stage('Deploy Container') {
            steps {
                sh 'docker rm -f synonyms-container || true'
                sh 'docker run -d -p 5001:5000 --name synonyms-container synonyms-app'
            }
        }
    }
}