
pipeline {
    agent any

    environment {
        CONTAINER_ID = ''
        SUM_PY_PATH = 'C:\\Users\\Ochu-Ette\\Documents\\docker-jenkins-project\\sum.py'
        DIR_PATH = 'C:\\Users\\Ochu-Ette\\Documents\\docker-jenkins-project'
        TEST_FILE_PATH = 'C:\\Users\\Ochu-Ette\\Documents\\docker-jenkins-project\\test_variables.txt'
    }

    stages {

        stage('Build') {
            steps {
                echo 'Building Docker image...'

                bat "docker build -t sum-python \"${env.DIR_PATH}\""
            }
        }

        stage('Run') {
            steps {
                script {
                    echo 'Starting Docker container...'

                    def output = bat(
                        script: '@docker run -d sum-python',
                        returnStdout: true
                    )

                    def lines = output.trim().split('\r?\n')
                    env.CONTAINER_ID = lines[-1].trim()

                    echo "Container ID: ${env.CONTAINER_ID}"
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    echo 'Running automated tests...'

                    def testLines = readFile(env.TEST_FILE_PATH).split('\r?\n')

                    for (line in testLines) {

                        if (line.trim().isEmpty()) {
                            continue
                        }

                        def vars = line.trim().split(/\s+/)

                        def arg1 = vars[0]
                        def arg2 = vars[1]
                        def expectedSum = vars[2].toFloat()

                        def output = bat(
                            script: "@docker exec ${env.CONTAINER_ID} python /app/sum.py ${arg1} ${arg2}",
                            returnStdout: true
                        )

                        def result = output.trim().split('\r?\n')[-1].toFloat()

                        if (Math.abs(result - expectedSum) < 0.000001) {
                            echo "SUCCESS: ${arg1} + ${arg2} = ${result}"
                        } else {
                            error "FAILED: ${arg1} + ${arg2}. Expected ${expectedSum}, got ${result}"
                        }
                    }
                }
            }
        }
    }

    post {
        always {
            script {
                if (env.CONTAINER_ID?.trim()) {
                    echo 'Stopping and removing Docker container...'

                    bat(
                        script: "docker stop ${env.CONTAINER_ID}",
                        returnStatus: true
                    )

                    bat(
                        script: "docker rm ${env.CONTAINER_ID}",
                        returnStatus: true
                    )
                }

                echo 'Pipeline cleanup completed.'
            }
        }
    }
}
